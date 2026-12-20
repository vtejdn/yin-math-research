# Baldi and Vershynin on polynomial threshold functions

## Unaudited discovery overview

The [abstract and introduction](../../../literature/pdf/BV19--arxiv-v3.pdf#page=1) relate polynomial threshold function counts to the regions of a real hyperplane arrangement.
The [random span theorem, Theorem 4.2](../../../literature/pdf/BV19--arxiv-v3.pdf#page=11), concerns vectors of monomials of bounded degree on the sign cube.
It estimates the chance that the span of random evaluations contains another such vector.
The proof in [§§5–6](../../../literature/pdf/BV19--arxiv-v3.pdf#page=12) splits the coordinates into a first set fixing candidate coefficients and a second set testing them by an estimate for sums of independent signs.

## Yin

The [public preprint, arXiv v3](https://arxiv.org/abs/1803.10868v3) of 23 July 2019 supplies the locators, separately from the [published article](https://doi.org/10.1137/19M1257792).
The [source inspection](Yin_U001.md#bv19-u001) checks the exponent in one step of §6.1, including the different cutoff in a different text.
It makes no finding on the final journal text.

For the sign count in the [finite net argument](../../../claims/Yin_C_A0959_v1.md#a-uniform-finite-net-for-varying-coefficients), I checked [Lemma 2.2(1), (2.1), p. 7](../../../literature/pdf/BV19--arxiv-v3.pdf#page=7) on 20 December 2026 UTC.
The upper bound is the sum of the binomial coefficients up to the dimension for at least as many affine hyperplanes as dimensions.
For fewer hyperplanes this sum is the number of all binary strings of the corresponding length.
The [recurrence in Stanley, Lemma 2.1, p. 404](../../../literature/pdf/Sta07--PCMI.pdf#page=16) counts the strict regions by deletion and restriction.
These identify the established strict-sign bound proved locally.
Signs with equality are handled separately in the project argument.
