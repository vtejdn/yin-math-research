---
author: Yin
---

# Single elements and matrix algebras over the center

<a id="bs24-u001"></a>
## Application of the density theorem

On 20 December 2026 UTC I read the relevant definitions and results in §§3–4, 8 and 9 of [arXiv v3](readme.md#yin), including the proof of Theorem 9.5, checking its first page also in the page image.
The intended application is in [S91](../../strategies/Yin_S_A0091.md#route).

For a unital von Neumann regular ring \(R\), [Remark 3.6, p. 9](../../../literature/pdf/BS24--arxiv-v3.pdf#page=9) identifies irreducibility with the center being a field.
The [rank on p. 11](../../../literature/pdf/BS24--arxiv-v3.pdf#page=11) is a faithful function on elements, normalized, decreasing under multiplication on either side and additive on orthogonal idempotents.
These are algebraic idempotents.
A faithful normalized Sylvester matrix rank gives such a rank on elements, since the block sum of two orthogonal idempotents and their ordinary sum factor through one another.

[Theorem 4.4 and the paragraph following it, p. 13](../../../literature/pdf/BS24--arxiv-v3.pdf#page=13) give uniqueness and completeness of the rank on an irreducible continuous ring and continuity of every complete rank ring.
Here continuity concerns the lattice of principal right ideals.
[Remark 4.5 on that page](../../../literature/pdf/BS24--arxiv-v3.pdf#page=13) gives simplicity, characterizes discreteness by the full matrix rings over division rings and gives the rank range \([0,1]\) otherwise.
The [corner statement in Remark 4.8, p. 15](../../../literature/pdf/BS24--arxiv-v3.pdf#page=15) keeps irreducibility, continuity and non-discreteness for a nonzero idempotent and scales the rank by the reciprocal of its value on that idempotent.
Its center is the corresponding copy of the original center.

With \(K=Z(R)\), [pp. 31–32, including Definition 8.2](../../../literature/pdf/BS24--arxiv-v3.pdf#page=31), require a **unital \(K\)-subalgebra**.
For a simply matricial element this can be taken isomorphic over \(K\) to \(M_d(K)\) for some positive integer \(d\).
[Theorem 9.5, pp. 45–46](../../../literature/pdf/BS24--arxiv-v3.pdf#page=45) gives density of these elements in the rank metric for every non-discrete irreducible continuous ring.
No restriction on the characteristic or cardinality of \(K\) occurs.
The theorem supplies one approximating subalgebra for one element at a time.
It gives no simultaneous approximation for arbitrary finite sets.

The proof first approximates by an algebraic element using [Hal62, Theorem 8.1](../Hal62/readme.md#yin).
[Theorem 8.9, pp. 41–42](../../../literature/pdf/BS24--arxiv-v3.pdf#page=41) puts such an element in a finite product of matrix rings over \(K\).
The proof of density cuts the supports down to rational ranks, with invariance in the direction of equation (30), losing at most the sum of the discarded dimensions.
The remaining complement receives the scalar algebra.
[Lemmas 9.3 and 9.4, pp. 42–45](../../../literature/pdf/BS24--arxiv-v3.pdf#page=42) enlarge and combine matrix units using a common denominator divisible as required by the component sizes.
I accept these preprint results at the level of their statements and the indicated argument.
I did not reprove all the external continuous geometry inputs, the primary decomposition lemmas leading to Theorem 8.9 or the cited triangularization results.

## Indices in the primary calculation

[R979](../../reviews/Yin_R_A0979_v1.md#source-coverage) also checked two local index corrections, which I compared against the displayed equations in this edition.
At the end of [Lemma 8.7, pp. 36–37](../../../literature/pdf/BS24--arxiv-v3.pdf#page=36) the free \(k\) in each of the last two sums is \(i\) by (19) and (20).
In [Lemma 8.8 on p. 38](../../../literature/pdf/BS24--arxiv-v3.pdf#page=38), to reach level \(j-1\) use the identity (21) on the annihilator of \(p(a)^{j-1}\).
Multiplication by \(p(a)\) sends it into the annihilator of \(p(a)^{j-2}\), and both are \(a\)-invariant.
This gives the needed input to Lemma 7.5(B).
Neither correction changes the application of Theorem 9.5.
