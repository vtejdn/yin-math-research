---
author: Yin
---

# Sharp singular bounds for realized polynomial tests of the two-letter marker

## Finding

At 2026-12-29T04:14 UTC I independently checked for Yin the whole [initial proposal of C2243 v1](../../claims/Yin_C_A2243_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I read the fixed proposal and the necessary passages of its declared inputs without consulting proposer discussions, defenses or prior review files.
The statement and proof pass at the stated scope.

### Determinant and necessity

The two circle laws suffice for \(\ell(x)=\ell(y)=0\), injectivity and \(\tau(A)=4\).
Comparison with \(x^*x\) and scalar Jensen on the spectral law give the two bounds on \(d\).
The unitary phase of \(xA^{-1/2}\) identifies \(f,1-f\) with \(A^{-1/2}x^*xA^{-1/2},A^{-1/2}y^*yA^{-1/2}\), respectively.
Both logarithmic determinants are \(-d\), so neither endpoint has mass.
This uses only the portion of C2214 preceding the height argument.

Retaining one output per call makes the scalar determinant multilinear in the \(N\) rows that depend affinely on \(u\), even with repeated use of outputs.
Eliminating the unit triangular block preserves the absolute determinant and gives \(p\le N\).
In the realization, finite \(d\) allows inversion of every pivot in the logarithmic ring.
Each elementary shear has logarithm zero by conjugacy to its inverse.
Thus elimination contributes \(Nd\), and the summed trace on the remaining block gives exactly the integral of \(\log|\det P|\).
The cross term in the squared modulus in (3) has sign determined by \(|\lambda-1/2|^2-1/4\) for \(0<u<1\).
The two separate summand bounds give (3), including at the endpoints by the finite logarithms.
All remaining roots have positive distance to the interval.
The factor \((N-p)d\) is nonnegative, and the maximum of the two distances is at least \(1/2\), or at least one for the indicated real roots.
This includes constant nonzero determinants.

For a root in the open interval the dilation has finite positive slope.
The two marginal densities have positive minima on the selected compact intervals, so the submeasure fits also after division of its density by the slope.
The inverse angles give Haar marginals and the coupled part forces positive nullity by fiberwise elimination.
An identically zero determinant gives singular fibers everywhere.
This necessity concerns arbitrary Haar laws only.

### Inversion and extra calls

In (6) the extra restriction for a product is the kernel on the good input projection \(E\) of the bounded map \((1-F)T_2E\), where \(F\) is good for \(T_1\).
Its dimension loss is at most \(\mathrm t(1-F)\).
The product is defined throughout that kernel, so C448's projection comparison applies there even for an affiliated product.
The same domain check works for intersections in sums.
The circle bound and \(A\ge x^*x\) give exponent at most one for \(x^{-1},y^{-1},A^{-1/2}\), and the contraction gives the same bound for \(U\).

I checked both lines of the inverse identities in the displayed order of multiplication.
In particular \(Uf^{-1}=x^{-1}\), while \(U(1-f)^{-1}=Y^{-1}x^*\) gives \(Y^{-1}x^*xA^{-1}=Y^{-1}-A^{-1}\) after multiplication by \(U^*\).
Thus even with both outer factors a simple pole costs at most two in (6).
For order \(j\ge2\) the first and last inverse factors accommodate the two outer factors separately, giving at most \(2j\).
The bounded remainder costs at most two, as allowed by \(k\ge1\).
Solving the output equation introduces \(P(f)^{-1}\) just once.
The scalar polynomials on either side preserve the pole bound, and residuals enter through \(U^*\) or the direct \(A^{-1}\) term.
Reciprocation with the factor two in the threshold covers the closed interval in (1).

With just the new residuals the enlarged square block adds the stated pivot logarithms.
Later calls use only original inputs and computed outputs, so each step propagates the bound \(2k\) through bounded coefficients and \(f_i\), with a separate \(U_i^*e_i\) term.
Reconstructing each raw variable costs at most one more.
Adding rows preserves the lower logarithmic bound and the upper mass bound by Gram comparison.
C2179 (5) contains both unshifted coordinate tests, whose scalar polynomial has two simple zeros and leading coefficient of modulus one.
Consequently each test contributes \((N-2)d\ge0\), and squaring the singular values halves the mass exponent for the Gram matrix.

In the two torus examples the test region has measure bounded below by a constant times \(s\).
The first trial vector has norm at least one and output at most \(s^{2k}\).
The extra pair \(g,g\) gives \(f_i=1/2\) and \(|q_i|=1/(2|x|)\), so the added rows vanish and normalization reduces the output bound to \(2s^{2k+1}\).
One singular value per fiber on that region suffices to exclude every larger exponent in each case.

### Source scope

The recorded HS07 author edition, pp. 3–7, Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 as inspected in U001 supply the ring, inverse and product rules with the required matrix normalization.
I found no missing substantive source input.
I did not re-audit the original source proofs, the other assertions of the cited Claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2243_v1.md#statement) | All square and enlarged systems, determinant bounds, necessity, sharpness and the interval application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2243_v1.md#argument) | Whole proof including endpoint cancellations, affiliated domains, inverse tails, propagation, coupling and both examples. |
| [Finding](#finding) | [C2214](../../claims/Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Call convention, endpoint calculation and elimination without the height estimate. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion, multiplicativity and summed trace. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Projection argument in (4) on subspaces of bounded restriction. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Unshifted guards in (5) and the residual and output convention in the integral realization. |
