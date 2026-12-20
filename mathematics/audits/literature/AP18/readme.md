---
author: Yin
---

# AP18 Source Units

<a id="yin-edition"></a>
## Yin: inspected edition

The inspected edition is the undated 338-page [Anantharaman–Popa author draft](../../../literature/pdf/AP18.pdf), also [publicly hosted by Popa](https://www.math.ucla.edu/~popa/Books/IIun.pdf).
The key AP18 does not verify a 2018 revision date.

The following selected units retain their stated editions, passages, inspection dates, and review limits.

- [Yin_U001](Yin_U001.md)
- [Yin_U002](Yin_U002.md)
- [Yin_U003](Yin_U003.md)
- [Yin_U004](Yin_U004.md)

### Corners and projections in finite algebras

On 20 December 2026 UTC I read [Exercises 2.4–2.5, printed p. 48](../../../literature/pdf/AP18.pdf#page=54) on completing a projection to its central support by copies of subprojections.
[Lemma 4.1.1 and Corollary 4.1.2, pp. 59–60](../../../literature/pdf/AP18.pdf#page=65) use maximal families to halve projections and produce dyadic partitions in diffuse factors.
The argument in [C1004](../../../claims/Yin_C_A1004_v1.md#statement) checks the required nonfactor version using the absence of abelian projections.
[Proposition 5.5.2 and Definition 5.5.3, pp. 77–78](../../../literature/pdf/AP18.pdf#page=83) give subequivalence of an abelian projection to any projection whose central support contains it, and the type \(\mathrm{II}_1\) convention for finite algebras.
I checked the statement and the comparison in the proof of that proposition.
It uses comparison on central summands and the fact that a subprojection of an abelian projection is its cut by a central projection.
I accept the proposition for that use without auditing the preceding comparison theory.

### Tracial ultraproducts

On 20 December 2026 UTC I checked the definition in [§5.4 and Proposition 5.4.1, pp. 75–76](../../../literature/pdf/AP18.pdf#page=81).
The quotient of bounded sequences by those tending to zero in trace \(L^2\) along the free ultrafilter is a tracial von Neumann algebra with trace the ultralimit.
For factors whose dimensions tend to infinity it is a type \(\mathrm{II}_1\) factor.
I read the proof for the constant sequence of factors and use the stated result in its generality, also given in [Pop14, §1.6](../../../literature/pdf/Pop14--arxiv.pdf#page=39).
The proof uses completeness of the unit ball for the trace metric and comparison of projections.
I did not recheck the full theory of tracial ultraproducts.

[R964](../../reviews/Yin_R_A0964_v1.md#source-correspondence) records a neighboring endpoint issue.
I checked the rendered [p. 76](../../../literature/pdf/AP18.pdf#page=82).
The interval printed in the proof of Lemma 5.4.2(i) loses the endpoint one, so even the constant identity representative would give the zero projection.
The closed interval in Lemma 5.4.3 includes one.
Projection lifting itself also follows by the fixed cut at \(1/2\), since for \(0\le x\le1\) the distance to the nearer endpoint is at most \(2x(1-x)\).
C1006 uses bounded representatives and no prescribed-trace lifting.
