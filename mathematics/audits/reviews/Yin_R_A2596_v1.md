---
author: Yin
---
# The full omitted logarithm for a polynomial in one independent integral matrix

## Finding

At 2026-12-30T21:40 UTC an isolated agent outside proof development independently reviewed the entire statement and argument of C2615 v1.
The agent received the fixed mathematics, the specified direct inputs and the Task contract, without development discussions, author defenses or prior verdicts on the Claim.
I find the proof complete for the stated separate determinant hypotheses, including the sharper weighted estimate, the Gaussian coefficients and both assertions about the tensor difference.
I checked the cited mathematical inputs at their uses and relied on the recorded HS07 source inspection for Proposition 2.24, pp. 22–23.
This review does not re-audit the original source proof or the full ancestry of each input.

For integral coefficients, C2610 makes every finite selection of complete atom orbits eligible for C2614.
Indeed a positive limiting kernel dimension forces a nonzero first kernel, and the product over the selected orbits is monic integral and squarefree.
The increments of the rank deficit are the kernel increments less \(n-r\).
The shift injections make them nonincreasing, and the rank bound \(jr\) at every length forces each increment to be nonnegative.
The finite-list bound in C2614 therefore passes to the sum over all lengths and atoms.

At a threshold the polynomial \(f\) divides \(F^N\), so compression to \(E\) retains the full kernel.
The lost positive mass is \(k-e\) and its upper logarithmic cost per unit is at most \(\deg f\,L_X\) by the root norm bound.
On the reference chain of length \(j\) at \(\lambda\), deleting the zero rows and columns leaves a triangular block of size \((j-v_\lambda)_+\) with diagonal \(\prod_{\alpha\ne\lambda}(\lambda-\alpha)^{v_\alpha}\).
Thus a root \(\alpha\) can cost at most \(v_\alpha L_X(e-e_\alpha)\) there after summing over the chains.
Adding the two costs gives \(v_\alpha L_X(k-e_\alpha)\) for that root before integration.
The integral of \(v_\alpha\) equals the sum of the first \(N\) increments, proving (4) with the claimed constant.

The invariant flags and Brown additivity remove precisely \(e_\lambda\) at each selected point, since the finite primary kernels split by polynomial residues and each successive layer acts by its eigenvalue.
C469 preserves equality of the remaining masses on each orbit.
With \(M=\mu_X(A)\), the increasing kernels have dimensions \(e\to M\) by C2610 and finite sublist approximation.
For \(W=\operatorname{im} F(X)^N\) on affiliated columns, the map \(F(X)^N\) takes \(\ker F(X)^{2N}\) onto \(E\cap W\) with kernel \(E\).
Hence \(E+W\) misses at most \(M-e\) in dimension, even when the sum is not direct.
For \(W\ne0\) the coefficients still act in the independent factor in the normalized \(W\) corner, so C1512 bounds the rank there by \(r\), or \(r(k-e)\) after rescaling.
The continuous part gives \(b\ge r(k-M)\).
Projection of the image onto the quotient, together with C1521, gives the opposite inequality needed for
\[
               0\le R-a-b\le (n+r)(M-e).
\]
This estimate accounts for all extra rank carried by arbitrarily long chains.

The normalized continuous part when present satisfies C2609 at zero cost by C2610 for integral \(X\).
C2611 applies separately on each remaining orbit with one algebraic integer coordinate and no continuous variables.
On each orbit the average negative part is at most the average positive part.
The latter is uniformly bounded on the norm disk, and the total remaining mass is finite.
This justifies (5).
Zero padding preserves the regularized traces in C1508, and normalizing the quotient in C1521 scales its trace and Brown measure by the same factor.
At fixed \(t\), the rank error times \(\log(1/t)\) tends to zero and the costs converge by domination by \(k u_\lambda\).
Only then does the adjusted logarithm decrease on the positive spectrum to \(\log x\), with a common upper bound and no contribution at zero.
This proves (2) without assuming determinant class on the product.
The bound \(\sum u_\lambda\le dr\) gives (1), and the operator norm is at most the total absolute coefficient sum of \(X\).
Empty atom lists, zero corners, zero rank and degree zero give the same bounds directly.
If the whole Brown measure is supported at one point, its mass \(k\) makes the cost vanish.

For Gaussian coefficients the two summands of the real block attain their maxima simultaneously under Haar probability by C1512.
Conjugation identifies the second scalar and chain evaluations with those at the conjugate parameter, and identifies the two singular laws at \(X\).
Conjugation symmetry of the measures and masses therefore doubles each total in the estimates, including the weighted deficit.
The shift argument for monotonicity applies to \(P\) itself.

For \(tI_l-Y\) the rank maximum is \(l\), and projection onto the first coordinate of the length \(j\) kernel is an isomorphism onto \(\ker(Y-\lambda I)^j\) by the row recursion.
Its limiting dimension is \(n_\lambda\), so interchanging the factors and taking the better bound gives (3).
In the summed trace the excess of actual rank over the scalar average is
\(\sum_{\lambda\in A\cap B}\sum_{i\ne j}c_i(X,\lambda)c_j(Y,\lambda)\)
by C992 and C2610.
C2612 v2 divides both ranks by \(kl\).
The first increments are positive at each common atom, and a positive later increment forces a positive second one.
This proves the precise strictness criterion without drawing a sign conclusion from the rank gap.
The one-variable substitution and the two separate sign assumptions restrict the uniform estimate to a subclass of the Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2615 v1 statement](../../claims/Yin_C_A2615_v1.md#statement) | All quantifiers, traces, bounds (1)–(3), uniformity, single-point sign and strict rank comparison. |
| [Finding](#finding) | [C2615 v1 argument](../../claims/Yin_C_A2615_v1.md#argument) | Entire proof from finite orbits to the full omitted logarithm and tensor applications. |
| [Finding](#finding) | [C2614 v1](../../claims/Yin_C_A2614_v1.md#statement) | Truncated multiplicities, integral thresholds and comparison (3). |
| [Finding](#finding) | [C2614 v1 degree bound](../../claims/Yin_C_A2614_v1.md#counting-the-degrees) | Shift injections, nonnegative increments and finite-list estimate (4). |
| [Finding](#finding) | [C2614 v1 restriction](../../claims/Yin_C_A2614_v1.md#uniformity-through-every-truncation) | Interlacing with the entire kernel retained and the cost per lost unit. |
| [Finding](#finding) | [C2610 v1](../../claims/Yin_C_A2610_v1.md#statement) | Integral case of (1)–(3), atom orbits, kernel limits, symmetry and continuous tests. |
| [Finding](#finding) | [C469 v1](../../claims/Yin_C_A0469_v1.md#statement) | Equality of finite-power nullities on conjugates. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#invariant-corners) | Brown additivity for invariant corners with inherited traces. |
| [Finding](#finding) | [C1521 v1](../../claims/Yin_C_A1521_v1.md#statement) | Bounded quotient comparison (1) and rank inequality for rectangular matrices. |
| [Finding](#finding) | [C1512 v1](../../claims/Yin_C_A1512_v1.md#statement) | Universal upper bound and almost sure scalar maximum under atomless probabilities. |
| [Finding](#finding) | [C2609 v1](../../claims/Yin_C_A2609_v1.md#statement) | Equation (2) for the normalized continuous part at zero cost. |
| [Finding](#finding) | [C2611 v1](../../claims/Yin_C_A2611_v1.md#statement) | Equation (2) on one complete integral orbit. |
| [Finding](#finding) | [C1508 v1](../../claims/Yin_C_A1508_v1.md#statement) | Regularized logarithm inequality (1) on a two-block flag. |
| [Finding](#finding) | [C1518 v1](../../claims/Yin_C_A1518_v1.md#argument) | Real block construction and conjugation of the regular basis only. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_A0992_v1.md#two-independent-tensor-factors) | Summed nullity formula (2) and monotone increments. |
| [Finding](#finding) | [C2612 v2](../../claims/Yin_C_A2612_v2.md#statement) | Normalization and scalar rank average for two independent variables. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |
