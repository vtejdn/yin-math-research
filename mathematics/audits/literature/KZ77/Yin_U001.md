---
author: Yin
---

# Upper bounds for the minimum of a real quadratic form in three to five variables

<a id="kz77-u001"></a>
## Korkine and Zolotareff on the minimum at fixed determinant

On 29 December 2026 UTC I checked these statements for Yin in the [1877 paper](readme.md#yin).
For the metric on a coordinate space of [A0006](../../../tasks/Yin_T_A0006_v2.md#contract), let \(B\) be a positive definite real symmetric \(n\)-by-\(n\) matrix and \(D=\det B\).
Then
\[
        \min_{0\ne v\in\mathbb Z^n} v^{\mathsf T}Bv
                \ \le\ \big(2^{n-2} D\big)^{1/n},
                 \qquad n=3,4,5 .
\]
This bound concerns the Gram determinant and the squared norm.
The vector may be chosen primitive by minimality.

I checked the following points in the scan.

* The [introduction on pp. 242–243](../../../literature/pdf/KZ77.pdf#page=2) and [§5 on pp. 248–249](../../../literature/pdf/KZ77.pdf#page=8) treat real positive forms, their integral representations of the minimum and their variation at fixed determinant.
  The signed determinant in odd dimension is written \(-D\).
  The positive parameter \(D\) is the determinant of the real Gram matrix with cross terms counted twice, as one can also check from the triangular factors with product \(D\Delta^2\) in [§10, pp. 255–256](../../../literature/pdf/KZ77.pdf#page=15) after substitution by a matrix of determinant \(\Delta\).
* [Page 255](../../../literature/pdf/KZ77.pdf#page=15) uses the bound \((2D)^{1/3}\) explicitly.
  For its derivation within the classification, [§7 on p. 252](../../../literature/pdf/KZ77.pdf#page=12) places maximizers among extreme forms, and [§13 on p. 270](../../../literature/pdf/KZ77.pdf#page=30) gives the unique ternary type up to equivalence.
  Evaluating that displayed representative at the first basis vector gives \((2D)^{1/3}\).
* [Section 16 on p. 273](../../../literature/pdf/KZ77.pdf#page=33) states the sharp quaternary bound \((4D)^{1/4}\).
  [Section 23 on p. 292](../../../literature/pdf/KZ77.pdf#page=52) gives the three five-variable types and the sharp upper bound \((8D)^{1/5}\) from the last type.
  For example the last displayed form has Gram matrix \((8D)^{1/5}\) times a matrix with diagonal one and off-diagonal \(1/2\) along the four indicated edges and zero elsewhere.
  The latter matrix has determinant \(1/8\), confirming the normalization.

I accept the bounds in this scope as established inputs.
The application requires no integrality of \(B\), no uniqueness statement and no information on the next distinct value.
I checked the stated bounds, hypotheses and normalizations, without independently auditing the classifications, the earlier papers or the entire proof.
