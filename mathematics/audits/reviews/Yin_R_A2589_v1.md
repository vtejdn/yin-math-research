---
author: Yin
---
# From scalar integer polynomials to matrix determinants for independent laws

## Finding

At 2026-12-30T21:03 UTC an isolated agent outside proof development independently reviewed the full statement and argument of [C2609 v1](../../claims/Yin_C_A2609_v1.md#statement).
I found the proof valid, including the converse for atomless laws and the necessity of the group sign condition.
I used the fixed mathematical texts and source passages identified below, with no prior findings on the proof, development discussion or author defense.
I checked the cited project results at their actual uses and took their underlying results as inputs.
This review does not certify their entire supporting chains or completion of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), which also asks about groups outside the sign hypothesis.

**Atoms and rank.**
At a transcendental atom of mass \(a\), the difference polynomial from the two-dimensional subdivision gives coefficient \(1-a(n+1)/2<0\) on \(\log N\) in the upper bound for the integral, whereas the lower bound is at least \(-nc_i\) for the fixed \(n\).
At algebraic atoms the scalar test includes the zero itself.
Independence and absence of atoms now exclude every proper polynomial zero set by conditioning on the other coordinates.
This verifies [C1512 (1)–(2)](../../claims/Yin_C_A1512_v1.md#statement) for the product law, including when some marginals coincide.
For normal multiplication, spectral integration applies separately to the two signs of the logarithm on the positive spectrum, with integrable positive part by the degree bound and the logarithmic moments.
For a bounded commuting tuple in the separate factor, the rank equality gives precisely the hypothesis of [C1521 (2)](../../claims/Yin_C_A1521_v1.md#statement).

**Approximation and source coverage.**
I checked Orloski and Sardari, [arXiv:2302.02872v2, pp. 1–6](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) and [pp. 27–30](../../literature/pdf/OS23--arxiv-v2.pdf#page=27), against the [edition note](../literature/OS23/readme.md#yin).
I accept Theorem 1.5 on p. 4 for the monic irreducible integer approximation used here.
On p. 27 the auxiliary \(w\) is integral and the displayed \(h_n\) satisfies Eisenstein at two since its low part is \(4w-2\) and its nonleading high coefficients are even.
The name \(w\) in the Eisenstein sentence poses no obstruction.
Theorem 1.2 gives the stated context, but the reduction uses neither Proposition 3.1 nor the identical-law conclusion of Theorem 1.8.
I found no missing source input at this scope and did not re-audit the full proof of Theorem 1.5.

Disk averaging preserves the tests by the [circle identity](../../claims/Yin_C_A1519_v1.md#circular-means).
The unchanged bounded real marginal density after rounding gives both the rectangle bound and the uniform potential error \(O_s(r)+1/(mr)\).
The interval contribution pays for this error at each root since \(\log 8-1>1\).
It also gives transfinite diameter at least \(8/e\) by averaging pairwise log distances.
The symmetric union of parallel segments has empty interior and connected complement, as required.
The common bounded neighborhood allows diagonal selection with strictly increasing degrees.

**Successive limits.**
For fixed \(w\) at most one selected irreducible polynomial vanishes there.
After that exception, lower truncation of the kernel gives the asserted upper limit by weak convergence.
If the root disk has radius \(R\) about zero, the adjusted kernels in [C1524 (6)](../../claims/Yin_C_A1524_v1.md#means-of-one-potential) are bounded above by \(\log(1+R)\), including at exceptional roots.
Reverse Fatou against the finite representing measure therefore gives C2609 (6) even with infinite negative part.

The [comparisons in C1524 (8)–(10)](../../claims/Yin_C_A1524_v1.md#successive-limits) work for each pair of remaining test tuples with a constant independent of the first time parameter.
Division by that parameter identifies the same \(q\) for all these tuples.
For each first slice with finite constant, the pointwise comparison gives decay rate at least \(q\), so the adjusted averages decrease.
An identically minus infinite slice stays identically minus infinite.
The [closure properties of C1519](../../claims/Yin_C_A1519_v1.md#compactness-and-the-closure-assertions) apply on each compact averaging support.
For a fixed tuple, the Lipschitz bound extends the directional inequalities to real directions and bounds \(a(s,v')-qs\) by \(\sum_{i>1}D_i v'_i\).
Taking first time \(Rs\) at remaining times \(Rv'\) gives the matching upper limit after division by \(R\), hence the supremum in (10) is the actual new decay rate.
Induction thus gives a finite nonnegative integral of \(G_p\) for every fixed \(p\).
Monotone passage under a compact upper bound forces the averaged first slice to have finite constant and slope \(-q\), giving \(L_p(u)\ge0\) before choosing the approximating sequence.
No uniform comparison over the family of polynomials is required.

**Matrix passage and costs.**
The [slice representation](../../claims/Yin_C_A1521_v1.md#testing-integral-directions) uses the inherited corner trace \(h\).
In [C1525 (4)](../../claims/Yin_C_A1525_v1.md#realizing-one-integral-direction) all chosen tests are monic integral and finite, so the clearing exponent is zero and the amplified logarithm is \(m f_{\mathbf p}(tv)\).
At time zero the law obtained by averaging each finite fiber over the Haar phase is atomless since a fixed root determines the phase, including when \(v_i=0\).
The section sign follows from [cyclic permanence](../../claims/Yin_C_A1515_v1.md#integrality-of-the-sections), Gaussian realification and preservation of the output Gram matrix under the partial isometry.
Thus the directional conclusion of C1525 applies before imposing its separate potential comparison on target laws.

In [corner removal](../../claims/Yin_C_A1525_v1.md#removing-the-corner), the central substitution gives \(|A|^{2j+3}\) on \(e\), so C1512 gives full maximum corner rank.
For positive \(\rho\) the finite lower bound on the full corner logarithm forces product rank \(\rho\).
Conjugation symmetry matches the two positive singular laws, and [C1523 (2)](../../claims/Yin_C_A1523_v1.md#products-of-equal-rank) counts two outer factors and \(2j+1\) inner factors.
Division removes the finite outer contribution, while rank zero gives zero directly.

In the circle mixture the terms replacing at least two coordinates have weighted upper bounds \(O(L^{-1})\), leaving exactly the singleton cost \(\rho\sum_i d_i c_i\).
Tail replacement loses at most the discarded logarithmic moment per root, and eventual equality in the coupling permits reverse Fatou with the common integrable upper bound.
For the trivial group each nonzero single-coordinate integer polynomial has maximum rank one and a null zero set, which proves necessity of each scalar bound.
For \(z-w\), independence and atomlessness give zero mass to the diagonal even for identical marginals, proving (4).
Taking degree zero in every coordinate recovers \(D(H)\) on square integral matrices, so any failure of that sign already violates (2).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2609 statement](../../claims/Yin_C_A2609_v1.md#statement) | All hypotheses and conclusions, including (1)–(4), optimal costs and the sign condition. |
| [Finding](#finding) | [C2609 argument](../../claims/Yin_C_A2609_v1.md#argument) | Entire proof, direct dependency uses, approximation, successive limits, matrix passage, costs and unbounded normal coordinates. |
