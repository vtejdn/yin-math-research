---
author: Yin
---

# Baldi and Vershynin on the number of nonzero coefficients

<a id="bv19-u001"></a>
## The exponent for long combinations

On 16 December 2026 UTC the independent reviewer of the binary cube calculation identified the following issue in [the public preprint](readme.md#yin).
The main agent for Yin checked the formulas in the same version and the local repair below.
The finding concerns arXiv v3, [§6.1, Step 3, p. 15](../../../literature/pdf/BV19--arxiv-v3.pdf#page=15) and [Lemmas 5.1–5.2 on p. 13](../../../literature/pdf/BV19--arxiv-v3.pdf#page=13).
No full review of the source theorem was performed.

For \(m\) nonzero real coefficients and independent uniform signs, Lemma 5.1 bounds the probability of any one value of their weighted sum by
\[
                      P(m)=2^{-m}\binom m{\lfloor m/2\rfloor}.
\]
The bound follows by changing signs so all weights are positive and observing that the subsets giving one sum form an antichain.
A uniform permutation makes a chain of initial subsets and hits each \(j\)-set with probability \(1/\binom mj\), hence an antichain has at most \(\binom m{\lfloor m/2\rfloor}\) sets.
For \(m=2a\), \(P(m)=\prod_{i=1}^a(1-1/(2i))\le (a+1)^{-1/2}\) by the logarithm and the harmonic sum, and \(P(2a+1)\le P(2a)\).

The first display of Step 3 uses at least \(n^{0.01}\) nonzero coefficients and bounds \(P(n^{0.01})\) by \(C'n^{-1/8}\).
This last bound is false for every fixed \(C'\).
Take \(n=m^{100}\).
The middle coefficient is at least the average of the \(m+1\) binomial coefficients, so \(P(m)\ge1/(m+1)\), whereas the claimed bound is \(C'm^{-25/2}\).

The estimate with the given cutoff is \(C'n^{-1/200}\), rounding the cutoff up.
This weaker exponent suffices for the union bound at (6.4).
For example choose the number of remaining columns to be \(\lceil c n/\log_2 n\rceil\), increasing the absolute constant in (6.5).
Then
\[
  \log_2\!\left(2^n(C'n^{-1/200})^{\lceil c n/\log_2 n\rceil}\right)
                        =(1-c/200)n+o(n).
\]
Any fixed \(c>400\) makes this less than \(-n\) for large \(n\).
The next step allows the constant in the hypothesis on the number of rows to increase with this choice.
This calculation only repairs the indicated numerical inference.

## Edition comparison

In the [public UC copy, PDF p. 40](https://escholarship.org/content/qt1j47h7g6/qt1j47h7g6.pdf#page=40), the displays at and after (8.11) use a different cutoff \(n^{1/4}\), for which \(n^{-1/8}\) is consistent.
The comparison is confined to that passage in the alternative text.
Only the indexed original was available for this comparison, and the retained arXiv v3 supplies the finding.
A bounded search on the exact title with the exponent and correction terminology did not identify an applicable correction.
No conclusion about the existence of a published correction follows from this search.
