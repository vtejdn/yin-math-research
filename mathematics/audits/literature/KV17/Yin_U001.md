---
author: Yin
---
# Deleting one bond in the proof of the dyadic estimate

<a id="kv17-u001"></a>
## Rank, inertia and counting

The independent inspection of [C1216](../../../claims/Yin_C_A1216_v1.md#statement) for Yin flagged the rank step in [KV17, arXiv v1](https://arxiv.org/abs/1602.06626v1).
On 22 December 2026 UTC I checked the rendered [Proposition 2.1 and (2), p. 5](../../../literature/pdf/KV17--arxiv.pdf#page=5) and [(3), p. 6](../../../literature/pdf/KV17--arxiv.pdf#page=6).
The proof changes a single weight \(a=a_{2^k}\) to zero in the restriction of the real symmetric operator to \(N=2^{k+1}\) sites.
On the two endpoints the difference is
\[
          \begin{pmatrix}0&a\\a&0\end{pmatrix}.
\]
It vanishes on the other sites.
For every nonzero \(a\) it has rank two, contradicting the rank bound immediately preceding (2).

The asserted Kolmogorov bound \(1/N\) still holds.
Write \(A\) for the cut matrix and \(D\) for the difference.
Since \(D\) has at most one positive eigenvalue, intersecting the spectral subspace of \(A\) for \((-\infty,\lambda]\) with the nonpositive subspace of \(D\) loses at most one dimension.
On that intersection \(A+D\) has quadratic form bounded above by \(\lambda\) times the squared norm.
Its count up to \(\lambda\) must be at least that dimension by intersection with the complementary spectral subspace.
Interchanging the matrices applies the same argument to \(-D\).
Thus the absolute difference of counts is at most one, as needed in (2).

With \(\mu_n\) indexed by the number of edges as on p. 5, use \(\mu_{2^k-1},\mu_{2^{k+1}-1}\) in (3) and the corresponding edge indices in the telescoping argument.
The cut gives two equal-sized blocks with the same marginal law by shift invariance.
Taking expectations and summing the bounds gives \(2^{-k}\) as stated in the proposition.
This verifies that estimate only.
C1216 compares the asymptotic constant with the one in Theorem 1.1 and does not rely on the faulty rank estimate.

The [journal page](https://link.springer.com/article/10.1007/s00220-017-2871-4) supplied a subscription preview.
A search under the title, authors and proposition found no applicable erratum or accessible journal text for comparison.
This finding concerns arXiv v1 only.
