---
author: Yin
---

# Independent review of logarithmic deviations under a spectral gap

## Finding

At 2026-12-31T17:21 UTC an isolated agent outside proof development reviewed the entire statement and argument of C2779 v1 for Yin.
The initial mathematical inputs were the claim, the hypotheses and equation (1) of C1926 v1 on conditional normalization, and the A0006 v2 contract.
No prior assessments, reviews or development discussions were supplied.
I find the argument valid for all the stated inputs, including infinite costs and finite matrix amplifications.
I checked the applicability of the normalization theorem as a given input.
Its proof, the introductory comparisons and a wider literature audit were outside this review.
The estimates alone settle neither determinant finiteness nor the uniform bounds in the contract.

### Resolvents and unbounded inputs

Both polar factors in the congruence calculation are unitaries because the factors being decomposed are affiliated units.
Compression to a kernel projection of \(T=P+R\) gives a sum of two positive squares equal to zero, forcing that projection to vanish.
The normalized inputs \((I\pm B)/2\) are positive units, so \(B\) has no spectral mass at either endpoint and the scalar hyperbolic cosine of the relative logarithm is \((I-B^2)^{-1/2}\).
The common addition gives \(C^*C\le I\) by congruence of \(T\le T+2A\).
For a left contraction the upper singular space of the product has zero intersection with the low singular space of the original operator at the same threshold.
The trace dimension inequality and passage to adjoints therefore justify both contractions in (5), even when the logarithmic integral diverges.

For bounded inputs and \(x>0\), the strict norm bound on \(B_x\) is locally uniform.
Cyclicity reduces the derivative of (5) to \(\mathrm t(B'_xB_x(I-B_x^2)^{-1})\), with the two terms of \(B'_x\) contributing equally.
Adding the two inverse formulas gives \(A_x+C_x=4T_x^{-1/2}(I-B_x^2)^{-1}T_x^{-1/2}\).
Inverting \(A_x(A_x+C_x)^{-1}C_x\) gives \(C_x^{-1}+A_x^{-1}=T_x\), also in the reversed order.
Thus the symmetric quadratic expression expands to \(A_x+C_x-4T_x^{-1}\) before its factor \(1/2\).
The lower bound \((A_x+C_x)^{-1}\ge xI/2\) yields \(x/4\), and \(ds=dx/x\) cancels one power of \(x\) in the squared resolvent difference.
Common addition bounds the initial cost on each finite integration interval, giving (6) without a limit assumption at zero.

For \(e=e_n\), \(ePe\le eTe\le ne\), and a kernel inside the corner would annihilate \(P^{1/2}\).
The same holds for \(R\), and the sum after replacement is \(eTe+2(I-e)\), so (5) uses \(eBe\).
The decomposition \(P-P_n=(I-e)(P-I)+eP(I-e)\) gives the claimed rank bound by the left and right supports.
The resolvent identity preserves that bound in the affiliated algebra.
The bounded differences of the two \(f\)-values therefore converge to zero in trace square norm at every shift since \(e_n\uparrow I\).
Contraction of (5) and Fatou's lemma now give the full integral estimate.

### Normalization, integration and products

The fixed algebra is unital and dividing the finite trace by its mass leaves the expectation unchanged.
This verifies the hypotheses of C1926 (1) also with the matrix trace.
The scalar tangent at \(1/2\) gives the lower bound for \(g_s\) after expectation, and \(g_s\le I/2\) gives the coefficient \(b_s-1/2\) in the differential inequality for \(w_s\).
The derivative is valid in norm since the first two derivatives are bounded polynomials in \(u_s\).
Orthogonality gives exactly the variance term.
For \(s\ge t\ge0\) the integrating factor ratio is at most \(\operatorname{sech}((s-t)/2)\), whose integral in \(s\) is \(\pi\).
Only the finite scalar integral \(\mathrm t(I)\log 2\) is subtracted on each half-line.
The inverse input supplies the negative half-line, with the same variance reflected, and the two logarithms give \(2h(P,D)\).
The gap applies to the bounded \(u_s\), and \(aD=D\) makes the costs in (6) exactly \(h(P,aP)\).
This gives \(2\pi/\lambda\) in (2).

For (7), on the low spectral projection \(q\) of \(|Y|\) the restriction \(Yq\) is bounded.
If \(r\) is the high projection of \(|X|\), imposing \(rYq=0\) on vectors in \(q\) costs at most \(\mathrm t(r)\) by polar decomposition.
The remaining vectors lie in the domain of the ordinary product with the stated norm bound.
Intersecting with the high spectral bands and applying the same argument to the inverse controls both strict logarithmic tails.
Layer integration and \(\cosh(2u)\le\cosh^4u\) give the factor four.
Since \(c\) fixes \(D\) and preserves the trace, both factors in the displacement have cost \(h(P,D)\), yielding eight.

### Shears and powers

The gap and fixed algebra amplify entrywise, with squared norms summed over entries.
The polar isometry in (8) identifies the two support corners with equal traces, leaving identities on the complements.
Each of the reciprocal singular values contributes \(\tfrac12\log(1+z^2)\), hence the diagonal sum gives exactly (8).
Polar decomposition of \(X\) and \(aX\) then reduces the relative cost to that of \(S(v(aZ-Z))\).

Compression of the positive unit \(D\) gives an injective \(D_{11}\) by the same kernel argument as above.
The identities \(4vD_{11}Z_v=2D_{12}\) and \(D_{21}Z_v=Z_v^*D_{12}\) verify \(DR_0=R_0^*D\) in the stated order.
The conjugated involution is self-adjoint and hence unitary.
The upper right entry of \(XR_0X^{-1}\) is \(4v(Z_v-Z)\), giving the scale \(2v\) after the sign change.
The two outer factors have equal cost \(h(P,D)\) by inversion and polar decomposition, giving \(16\pi/\lambda\) in (3) with one \(Z_v\) independent of \(c\).
Only the displacement term is needed for (4), so measurability of a choice of \(Z_v\) is immaterial.
The scalar integrand is of order \(y^{1-p}\) at zero and \(y^{-1-p}\log y\) at infinity, justifying cancellation of the finite positive integral for \(0<p<2\).
Conjugation by each unitary in \(N'\cap M\) fixes \(N\), and right multiplication converts each displacement to the corresponding commutator with unchanged singular law.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2779 v1 statement](../../claims/Yin_C_A2779_v1.md#statement) | All hypotheses and conclusions, including quantifiers, constants, amplifications and commutators. |
| [Finding](#finding) | [C2779 v1 argument](../../claims/Yin_C_A2779_v1.md#argument) | Entire proof of (2) through (4), including the auxiliary estimates (5) through (8). |
| [Finding](#finding) | [C1926 v1 conditional normalization](../../claims/Yin_C_A1926_v1.md#conditional-normalization) | Hypotheses and applicability of (1) only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, without a completion review. |
