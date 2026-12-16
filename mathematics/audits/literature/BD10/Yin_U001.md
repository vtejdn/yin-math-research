---
author: Yin
---

# Leading terms in the Wronskian of a family of power series

<a id="bd10-u001"></a>
## Remainder terms in Lemma 3

On 15 December 2026 UTC the reviewer of [C703](../../../claims/Yin_C_A0703_v1.md#statement) noted a problem in one estimate in [arXiv v1, Lemma 3, p. 3](../../../literature/pdf/BD10--arxiv.pdf#page=3).
I checked the statement and the calculation there together with [Theorem 1 and Lemmas 1–2, pp. 1–3](../../../literature/pdf/BD10--arxiv.pdf#page=1).
The field has characteristic zero.
After a constant change of basis giving distinct orders of vanishing \(d_j\), write \(g_j=a_j x^{d_j}+O(x^{d_j+1})\) with \(a_j\ne0\).

The multiplicative error formula for each differentiated leading monomial in Lemma 3 can fail when \(d_j<i-1\).
For \(g_j=1+x\) and \(i=2\), the derivative of the leading monomial vanishes and the derivative of the series is one.
In the Laurent series field the correct entry of the Wronskian matrix is
\[
           g_j^{(i-1)}
              =a_j x^{d_j-i+1}
                   \big((d_j)_{i-1}+x r_{ij}(x)\big)
                \qquad(r_{ij}\in K[[x]]) ,
\]
where \((d)_k\) is the falling factorial.
This follows by differentiating every term, with zero permitted as its falling factorial.
Extracting \(a_jx^{d_j}\) from column \(j\) and \(x^{-i+1}\) from row \(i\) leaves a determinant reducing modulo \(x\) to the Vandermonde determinant on the \(d_j\).
This determinant is nonzero, proving the same conclusion.
The [coefficient calculation in C703](../../../claims/Yin_C_A0703_v1.md#choosing-a-direction-on-a-finite-torus) gives the same correction without factoring each entry.
No comparison of this step with the journal edition or full audit of the paper was made.
