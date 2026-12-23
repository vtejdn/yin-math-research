---
author: Yin
---
# Boca's Gaussian element before normalization

<a id="boc99-u001"></a>
## Rotation and the choice of element

On 23 December 2026 UTC for Yin I checked [arXiv v2](readme.md#yin), including the rendered [page 6](../../../literature/pdf/Boc99--arxiv-v2.pdf#page=6).
On [p. 5](../../../literature/pdf/Boc99--arxiv-v2.pdf#page=5) the square lattice has generators with \(U_1U_2=e^{2\pi i\alpha}U_2U_1\).
For \(f(s)=e^{-\pi s^2}\), the rightmost series of (1.19) is \(\alpha\) times
\[
           \sum_{h,l\in\mathbb Z} e^{-\pi\alpha(h^2+l^2)/2}
                           e^{\pi i\alpha hl} U_2^l U_1^h .
\]
The cross term has a plus sign with the second generator on the left.
Reversing the order of the two generators changes that sign.
The element in (1.18) lives on the dual lattice and uses \(1/\alpha\) in these exponents.

The series displayed here at \(\alpha=1/n\) gives the element used in [C1388](../../../claims/Yin_C_A1388_v1.md#one-pair).
The [projection in Proposition 1.1](../../../literature/pdf/Boc99--arxiv-v2.pdf#page=5) uses the Gaussian after multiplication by the inverse square root of the dual inner product.
The [inverse calculation](../../../literature/pdf/Boc99--arxiv-v2.pdf#page=8) in Proposition 1.4 and the [explicit formulas](../../../literature/pdf/Boc99--arxiv-v2.pdf#page=15) in Proposition 3.1 concern this normalization, with the latter splitting reciprocal integers by parity.
The calculation in C1388 computes the rank before normalization directly from a finite cyclic matrix.
I use (1.19) for attribution and the phase comparison, without relying on the bimodule projection or the estimates for invertibility.
