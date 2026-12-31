---
author: Yin
---

# Independent review of horizontal propagation for the graph projection

## Finding

At 2026-12-31T10:59 UTC an isolated agent acting for Yin, with no role in developing the proof, checked the full statement and argument of C2728 v1.
The agent read the fixed mathematics and the relevant contract, then checked the graph formulas of C2210 v1 and the distinction between the weights in C2727 v1.
No prior findings, development discussion or author defenses were supplied.
Both estimates and both obstructions to improving the exponents hold as stated.

For \(t=(1-s)/(1+s)\), the quotient \((z+t)/(1+tz)\) is unimodular almost everywhere and its graph has lower left projection block equal to half the quotient.
At \(s=0\) the quotient is one almost everywhere, including in the sense needed for a spectral atom at zero.
Its constant coefficient for general \(s\) is \(t\), and \((1-t^2)(-t)^{n-1}/2=(-1)^{n-1}f_n(s)\) for \(n\ge1\).
This verifies the two zero-height differences, the single positive-height block and the adjoint rule for negative heights for arbitrary complex \(A\).
Polynomial approximation in \(x\) gives the support assertion even when \(J\) is uncountable.

The contour argument admits the explicit strip width \(t_K=1/K\).
For a shift of size \(t\le t_K\), the bounds \(1/2\le |1+s(w)|\le 1+2K^2\) give
\[
 |a_n(s(w))|\le
 4\exp\left(-\frac{2K^2(n-1)\theta^2}{\pi^2(1+2K^2)^2}
             +4K^2nt^2\right).
\]
Restoring \(n\) in the negative term costs a bounded factor even at \(n=1\).
The shift with \(\alpha_K=1/(8K^2)\) leaves at least \(\alpha_K h_n(|j|)/2\) of exponential decay before absorbing the polynomial factor from the differences.
The sign of the shift and the multiplier \((1-e^{iw})^r\) agree with the backward difference convention, including \(j=0\) with no shift.
In each product difference all indices lie in an interval of length at most four, so a nonzero cutoff error forces the index of the other factor to have modulus at least \(N-4\).
The Gaussian and geometric sums cost \(O_K(\sqrt n)\).
The fourth difference thus gives the extra factor \(O_K((ns)^{-2})\) for \(ns\ge1\), while the zeroth difference covers \(ns\le1\).
Multiplication by \(2s\) forces vanishing at zero and gives the degree and error bounds in (3).

The summed matrix trace gives Parseval with no factor depending on dimension.
The support radius of \(q_{n,N}(x)\) is at most \(4N+2\), and \(8N+2\le10N\) verifies the shell factor \(100\) in the exponent.
The initial shell has bounded weight and the subsequent exponents grow at least geometrically.
The positive-height integral sum is bounded by \(3\mu_x((0,\infty))\) before the constants from (3) and the shells, by splitting at \(\lfloor1/s\rfloor\) and treating \(s>1\) separately.
At height zero the two squared remainders cost at most \(2r(A)(K^2/(1+K^2))^{2N}\), so any further decrease to \(c_K<\log(1+K^{-2})\) suffices there.
These estimates also cover \(A=0\) and introduce no group, support-size or matrix-size dependence.

The two ranges of \(h_n\) control the horizontal second moment, and the identity coefficient of \(P^{(0)}\) contributes zero to that moment.
Symmetry and subadditivity give the two-sided displacement difference bound \(H|g|\).
The mixed term \(|g|\log(1+|n|)\) is controlled by the horizontal second moment and the vertical first moment by Young's inequality.
The absolute comparison applies to finite partial sums and gives the asserted equivalence without subtracting infinite sums.
It concerns the same displacement in both factors of \(F\).

For \(A=1-u\) one may take \(K=2\), with \(|u^j|=|j|\).
The integrable majorant in the rescaling follows from \(4\theta^2/\pi^2\le s\le\theta^2\).
The limiting integral is positive at \(a=0\) and continuous there, giving the stated squared lower bound for small fixed \(a>0\).
The modified exponent then grows at least as a positive multiple of \(n^{\min(\delta,1/2)}\).
At height one the other modification gives power \(\min(2,1+\delta)>1\), forcing absolute Laurent convergence on every compact subannulus of the punctured plane.
Both roots of \(u^2-3u+1\) are genuine poles since \(s=-1\) there.
This proves failure for each \(\delta>0\) and every positive exponent constant.

The comparison with reversible chains supplies no proof input.
This finding covers neither the separate logarithmic displacement in C2727 nor a resolution of the determinant lower bounds in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2728 v1 statement](../../claims/Yin_C_A2728_v1.md#statement) | All quantifiers, both estimates, uniformity, finiteness comparison and both sharpness assertions. |
| [Finding](#finding) | [C2728 v1 argument](../../claims/Yin_C_A2728_v1.md#argument) | Entire proof including the scalar approximation, trace and shell sums, length comparison and two obstructions. |
| [Finding](#finding) | [C2210 v1 graph](../../claims/Yin_C_A2210_v1.md#the-integral-questions) | The matrix in (2) and the rank convention. |
| [Finding](#finding) | [C2210 v1 exact example](../../claims/Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix) | Graph projection and Fourier coefficients used for complex matrices, including the zero spectral atom. |
| [Finding](#finding) | [C2727 v1 weights](../../claims/Yin_C_A2727_v1.md#two-displacements) | Identification of the single-displacement weight only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and scope of the lower-bound questions only. |
