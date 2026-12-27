# Bandeira and van Handel on the norm of matrices with independent entries

## Unaudited discovery overview

Bandeira and van Handel compare trace moments of a real symmetric Gaussian matrix with a variance profile to the moments of a smaller symmetric Gaussian matrix.
[Theorem 1.1, p. 3](../../../literature/pdf/BvH16.pdf#page=3) bounds the expected norm by a constant times \(\sigma+\sigma_*\sqrt{\log n}\), where \(\sigma\) is the square root of the largest row variance sum and \(\sigma_*\) is the largest entry standard deviation.
[Proposition 2.1, p. 6](../../../literature/pdf/BvH16.pdf#page=6) takes the comparison dimension to be the rounded maximum row variance sum plus half the trace power, when the maximum entry standard deviation is at most one.
The [proof on pp. 8–10](../../../literature/pdf/BvH16.pdf#page=8) groups walks by the order in which the vertices first appear.
[Corollary 3.6, pp. 15–16](../../../literature/pdf/BvH16.pdf#page=15) concerns a norm expectation for symmetric entry laws beyond the Gaussian case.

<a id="yin-walks"></a>
## Yin

On 27 December 2026 UTC I checked the title, authors, version and these passages in [arXiv 1408.6185v4](https://arxiv.org/abs/1408.6185v4), dated 10 August 2016, with 30 PDF pages.
The page locators here are for that version.
The [journal article](https://doi.org/10.1214/15-AOP1025) is in *The Annals of Probability* 44 (2016), 2479–2506.

For the centered sparse letters in F0012 the relevant comparison is the injective label count in [Lemmas 2.5 and 2.6 and the proof of Proposition 2.1, pp. 9–10](../../../literature/pdf/BvH16.pdf#page=9).
For a shape with \(v\) vertices in a walk of length \(2r\) on a signed Bernoulli graph of edge probability \(q\), the label count times the probability of the edges is at most \(n(nq)^{v-1}\).
The comparison on \(m=\lceil nq\rceil+r\) vertices has \(m(m-1)\cdots(m-v+1)\) injective labelings, and \(v\le r+1\) for the contributing shapes.
The application uses symmetric signs after taking an independent difference and omits loops on both sides.
It proves its own high moment inequality using the same counting method.
Proposition 2.1 treats Gaussian entries, and the expectation in Corollary 3.6 alone would not give the summable exception bound.
This note supplies attribution for the comparison and does not audit the paper as a whole.
