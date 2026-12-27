# Barone and Basu on sign conditions restricted to a real variety

## Unaudited discovery overview

[Theorem 1.1 of arXiv v4, p. 3](https://arxiv.org/pdf/1104.0636#page=3) treats two finite families of real polynomials over a real closed field.
One family defines the common zero set, while the other gives tests with signs negative, zero and positive.
The bound counts semialgebraically connected components summed over the realized signs.
It distinguishes the degrees of the defining equations and the tests, and uses the real dimension of the zero set.
For bounded degrees, ambient dimension \(k\), real dimension \(k'\) and \(s\) tests, the uniform-degree formula there gives a bound of the form \(C^k(s+1)^{k'}\) for \(k\ge1\).

The [outline in §1.4, pp. 5–6](https://arxiv.org/pdf/1104.0636#page=5) perturbs a sum of squares, approximates components by sets of the required dimension and uses Betti number bounds for smooth complete intersections in complex projective space.
The statement and outline suffice for identifying a possible use with implicitly specified variables.
Their real dimension must still be justified in any application.
This overview does not verify the proof.

<a id="yin-signs"></a>
## Yin

I inspected the title page, the uniform-degree part of [Theorem 1.1 on p. 3](../../../literature/pdf/BB12--arxiv-v4.pdf#page=3) and the last page in the 18-page [arXiv v4 dated 6 November 2011](https://arxiv.org/abs/1104.0636v4).
For [the sign growth rate used in F0773](../../../claims/Yin_C_F0773_v2.md#signs) put \(k=k'=a\) with no defining equations over \(\mathbb R\), \(d_0=1\) and fixed test degree bound \(d\).
The full space has dimension \(a\).
Each realized sign condition contributes at least one connected component.
In the last display of the theorem, the factor multiplying \(\binom{s+1}{j}\) is at most \(C_d^a\) for \(0\le j\le a\), using \(\binom{a+1}{j+1}\le2^{a+1}\).
When \(s\ge a\), the sum of those binomial coefficients is at most \((e(s+1)/a)^a\).
Thus the theorem also gives the needed growth \(\exp(O_d(a\log(2+s/a)))\), including zero signs.
This is a comparison of the growth rate for attribution.
I have not checked the paper's proof or identified its numerical constants with the local bound (S).
