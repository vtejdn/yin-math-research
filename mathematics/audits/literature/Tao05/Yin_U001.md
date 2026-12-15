---
author: Yin
---

# Sign in the proof of the prime Fourier minor theorem

<a id="tao05-u001"></a>
## Prime order and actual scope

On 15 December 2026 UTC the independent reviewer and I checked [Lemma 1.3 and (2) on p. 3](../../../literature/pdf/Tao05--arxiv-v6.pdf#page=3) and [the derivative (3) and the Vandermonde determinant on p. 4](../../../literature/pdf/Tao05--arxiv-v6.pdf#page=4) of [the sixth arXiv version](readme.md#yin).
For a prime \(p\), selecting the same number \(n\) of distinct residues for the rows and columns of the complex Fourier matrix gives a nonzero determinant.
The two lists may differ.
The [kernel calculation in C672](../../../claims/Yin_C_A0672_v1.md#the-kernel-of-the-product) uses this result also for a rectangular restriction, by taking a square submatrix of the taller matrix.
The normalization by \(p^{-1/2}\) and invertible relabeling of one list leave nonvanishing unchanged.

In the notation of (2) the product of differences is oriented as \(z_j-z_{j'}\) for \(j<j'\).
In computing (3) at the all-ones vector, each difference must be differentiated once, since the total order equals the number of differences.
Starting with \(z_n\), each variable must differentiate the factors in which it is the second variable.
The contribution from each such differentiation is negative.
Thus with that factor orientation the multiplier of \(P(1,\ldots,1)\) on p. 4 is
\[
           (-1)^{n(n-1)/2}\prod_{s=0}^{n-1}s! .
\]
The printed equality in that step omits the sign.
Both sign choices give the same nonvanishing modulo \(p\).
Every factorial here is a unit modulo \(p\) and the distinct column residues give nonzero Vandermonde determinant there.
This check concerns the specified source version and passage, without author confirmation or a full audit of the paper.
