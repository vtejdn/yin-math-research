---
author: Yin
---

# Independent review of finite kernel projections and logarithmic bounds from a generalized inverse

## Finding

At 2026-12-29T14:47 UTC I independently reviewed for Yin the entire [initial proposal of C2350 v1](../../claims/Yin_C_A2350_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed proposal and consulted its declared inputs without prior findings on the proposal, development discussion or author defenses.
I find the argument valid under the stated format and promises.
I then checked that two wording clarifications agree with the scope reviewed.
The projection formula following (4) uses the exact replacement \(C'=C(c')\).
In the final specialization the sum of absolute values of the integral coefficients of \(A\) bounds their nonzero count.

The support identities give \(CA=p\) and \(Cq=A^\dagger\) in the affiliated algebra, including at zero rank.
Right translation conjugates each second subgroup and leaves the first lists in one row unchanged.
Thus C2348 (4) applies to each bounded entry of \(p\) with the additive group of the product weights.
C2041 applies at the level of an actual group-ring idempotent for torsion-free \(G\).
In the integral case the projected coordinate vectors have squared norms zero or one, which forces the claimed coordinate decomposition by right translation.

For the free pair option the commuting cuts in each list leave a remainder of norm at most \(\eta^{-l_i}\|A_i z_i\|\).
One sequence \(\eta\downarrow0\) can tend to zero slowly enough for all finitely many remainders to vanish.
The disjoint prefix sets of C2338 force each cross-list pair of bounded pieces to have vanishing inner product since each piece is nearly invariant under its designated power.
The sum row then has squared norm tending to one.
The proof only needs a gap at each such marking.
The fixed rational gap, free pair and orbit restrictions each admit finite witnesses to violations.

For a relation, C2348 (5) gives \(X=DZ\) with integer combinations of the weights and words using the promised powers.
After expanding \(DZ\), C2334 applies to single abelian fractions with translated endpoints.
Fixing those combinations gives a rational subspace of relations through each vector and hence a rational basis with enumerable certificates.
The triangular equations retain the order of application of the inverses, so the graph estimate and strict moment tests of C2334 extend to this format.
Their finite cover gives (6), including the matrix case by intersecting entry kernels.
An empty complementary sphere requires no lower bound.

The tests for the expanded error fix the whole solution set on a word pattern.
On the span of its product vectors, linearity gives a common finite support from a basis and boundedness for every vector in the span.
C2348 therefore gives pointwise integer rows even for vectors outside the original product set.
A countable union of proper linear subspaces cannot exhaust this finite-dimensional complex span, so one row per coefficient suffices throughout it.
The enlarged relation tests preserve these identities locally.
Checking each proposed formula on all solutions involves only rational polynomial implications after splitting complex variables.
The resulting enumerable patterns cover the marking space, and compactness supplies a finite witness to coverage using finitely many of the enumerated restrictions.

In the inconsistent case the augmented minor remains unchanged on subtracting any complex column combination from \(Lb\).
Its modulus is at least one while the cofactors are \(O(H^{2j})\), also for \(j=0\).
The finitely many matrices \(L\) thus give a common lower bound of order \(H^{-2s}\) on distance, contradicting (4) by (6) for sufficiently small computable \(\gamma\).
For a consistent system the replacement column is \(O(H)\), giving the numerator exponent \(2j-1\) when \(j>0\).
When the consistent system has \(j=0\), zero weights suffice.

Each inverse cut loses rank at most \(1/R\) by the uniform circle distribution.
Telescoping and multiplication by \(q\) preserve the bound \(D/R\) on the total loss.
The retained part has norm at most \(1/(2t)\), strictly below the reciprocal threshold \(1/t\), so the trace estimate includes any atom at \(t\) for \(|A|\).
Integrating below \(H^{1-2s}\) costs a constant, and from there to one costs at most \((2s-1)\operatorname{rk}(A)\log H\).

**Sources and limits.**
I checked the cited project results at their interfaces and found no missing substantive source for these steps.
I checked Coste's October 2002 text on [printed pp. 11–12](../../literature/pdf/Cos00--october-2002.pdf#page=12) and [p. 28](../../literature/pdf/Cos00--october-2002.pdf#page=29).
I accept Theorem 1.9 and its rational coefficient remark for iterated elimination with Boolean operations.
I did not re-audit the root counting proof, the full proofs of the input Claims or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2350_v1.md#statement) | Single matrix, fixed format, integral height, spectral tolerance and logarithmic estimates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2350_v1.md#argument) | Whole proof, including both uniform alternatives, effective support, minors and tails. |
| [Finding](#finding) | [C2348](../../claims/Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Coefficient control, exact witnesses and transfer under the row hypotheses. |
| [Finding](#finding) | [C2334](../../claims/Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Rational certificates, moment tests, effective finite cover and matrix comparison. |
| [Finding](#finding) | [C2338](../../claims/Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Closed gap tests and pairwise prefix estimates. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Integer trace for a group-ring idempotent in the torsion-free case. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination for rational polynomial implications. |
