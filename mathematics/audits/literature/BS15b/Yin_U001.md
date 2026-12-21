---
author: Yin
---
# The deletion count in the first proof of Theorem 2.1

## The two sets of pairs

On 21 December 2026 UTC the independent reader of [C1151](../../../claims/Yin_C_A1151_v1.md#statement) drew attention to the deletion count in Boij and Smith.
I checked the rendered [p. 4 of arXiv v1](../../../literature/pdf/BS15b--arxiv-v1.pdf#page=4), the version used in the [earlier reading](readme.md#yin).
This observation concerns the first proof in that version.

In the notation of the page, \(\sigma\) is a subset of size \(j+1\) of \(\{1,\ldots,n+j+1\}\).
The printed set \(\mathcal X\) takes \(i\) in \(\{1,\ldots,j+1\}\) and also requires \(i\in\sigma\).
For \(I=0,n=1,j=0\) only one pair is then allowed, whereas the displayed count for \(\mathcal X'\) gives two.
The formula for deletion can also leave a subset outside the required ground set.
For \(n=j=1,\sigma=\{1,3\},i=1\) it gives \(\{3\}\), while the target subsets use \(\{1,2\}\).

One can instead count marked occurrences in monomials directly.
For a surviving monomial of degree \(j+1\) and a variable of exponent \(a>0\), mark an integer from \(1\) to \(a\).
Divide by the variable and retain both its index and the mark.
The resulting monomial survives because \(I\) is monomial.
For a target monomial of exponent vector \(b\) the possible pairs of indices and marks number at most \(\sum_i(b_i+1)=j+n+1\).
The original marked monomial is recoverable, which gives the stated inequality.
This issue leaves the bound of Theorem 2.1 intact, including its independent uses in [C972](../../../claims/Yin_C_A0972_v1.md#ordering-a-finite-space-of-scalar-polynomials) and [C1150](../../../claims/Yin_C_A1150_v1.md#counting-polynomial-dimensions).
I make no finding here about the other proof or the published version.
