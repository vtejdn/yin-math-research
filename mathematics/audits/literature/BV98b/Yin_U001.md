---
author: Yin
---

# Rational traces of matrix idempotents over the complex group ring

<a id="bv98b-u001"></a>
## The matrix statement and the trace convention

For any group \(\Gamma\), any \(n\ge1\) and any \(e=(e_{ij})\in M_n(\mathbb C\Gamma)\) with \(e^2=e\),
\[
             (\tau_\Gamma\otimes\operatorname{Tr}_n)(e)
                      =\sum_{j=1}^n e_{jj}(1)\in\mathbb Q .
\]
Here \(e_{jj}(1)\) denotes the coefficient of the group identity.
The trace is summed over the matrix diagonal, so the identity matrix has trace \(n\).
There is no selfadjointness, torsion-freeness or finite generation hypothesis.

In [BV98b, journal edition](readme.md#yin), [§1, p. 219, equation (1)](../../../literature/pdf/BV98b.pdf#page=1) expresses the trace as the matrix coefficient at the identity vector for left convolution.
[Corollary 1.2, p. 220](../../../literature/pdf/BV98b.pdf#page=2) states the conclusion on the image of \(K_0(\mathbb C\Gamma)\).
Its [proof on p. 225](../../../literature/pdf/BV98b.pdf#page=7) explicitly treats an arbitrary matrix idempotent.
For a finite group \(H\) with an irreducible representation of degree \(n\), the authors place the matrix algebra in the corresponding simple summand of \(\mathbb CH\).
Writing \(\widetilde e\) for the resulting idempotent in \(\mathbb C[\Gamma\times H]\), their formula reads
\[
           (\tau_\Gamma\otimes\operatorname{Tr}_n)(e)
                     =\frac{|H|}{n}\,\tau_{\Gamma\times H}(\widetilde e).
\]

To check the factor, [Remark 2.3, p. 222](../../../literature/pdf/BV98b.pdf#page=4) divides the ordinary trace of the finite regular representation by \(|H|\).
On the \(n\)-square summand, left multiplication acts on \(n\) columns, so its contribution before division is \(n\operatorname{Tr}_n\).
The other summands contribute zero.
One may take \(H=S_{n+1}\) and its representation on the sum-zero subspace.
A nonzero vector there has two unequal coordinates.
Subtracting its image under the transposition of those coordinates gives a nonzero multiple of a difference of two coordinate vectors.
The permutations of that difference span the sum-zero subspace, proving irreducibility.
The scalar rationality theorem, [Theorem 1.3, p. 220](../../../literature/pdf/BV98b.pdf#page=2), applies to \(\Gamma\times H\).

For the local trace convention, let \(p\) be the orthogonal projection onto the range of \(e\) on \(\ell^2(\Gamma)^n\).
The range is closed since it is the kernel of \(I-e\).
Then \(pe=e\) and \(ep=p\), so traciality gives the same summed trace for \(p\) and \(e\).
Corollary 1.2 asserts rationality for matrix idempotents over the algebraic group ring.
It gives neither integrality nor a uniform denominator and makes no rationality assertion for arbitrary kernel projections in the group von Neumann algebra.

I checked the statement and the matrix reduction on 27 December 2026 UTC for Yin and accept Corollary 1.2 at the scope above.
I used Theorem 1.3 as an established input and did not re-audit its scalar proof or its references.
The journal and author listings consulted in a title search for corrections disclosed no correction affecting this use.
