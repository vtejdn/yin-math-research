# Swartworth and Woodruff on Gaussian sketches of a symmetric matrix

## Unaudited discovery overview

For a real symmetric matrix \(A\), the Gaussian sketch \(GAG^{\mathsf T}\) gives simultaneous additive eigenvalue estimates on the scale \(\epsilon\|A\|_F\) with order \(\epsilon^{-2}\) rows.
[Algorithm 1 and Theorem 1 on p. 4](../../../literature/pdf/SW23--arxiv-v1.pdf#page=5) subtract the mean eigenvalue of the sketch before padding with zeros and sorting.
[The proof outline on pp. 4–5](../../../literature/pdf/SW23--arxiv-v1.pdf#page=5) separates a leading part and a spectral tail.
[Lemma 8 on p. 11](../../../literature/pdf/SW23--arxiv-v1.pdf#page=12) estimates the compressed tail relative to the scalar matrix given by the tail trace divided by the row count.

## Yin

On 29 December 2026 UTC I read these statements and the proof outline in [arXiv v1](https://arxiv.org/pdf/2304.09281v1#page=5) after searching for Gaussian sketches and the role of the Frobenius norm of the tail in singular value estimates.
For a \(d\)-dimensional input the product in Algorithm 1 requires \(G\) of size \(k\) by \(d\).
The preprint prints \(k\) by \(k\) there and uses \(n\) for the second dimension in Lemma 8.
I read the products with compatible dimensions as also indicated by the vector calculation just below Lemma 8.
The comparison for [S49](../../../strategies/Yin_S_A0049.md#route) concerns the trace contribution from discarded directions.
The preprint's additive estimate does not give the logarithmic comparison at zero used there.
I did not audit the proof or inspect the conference edition.
