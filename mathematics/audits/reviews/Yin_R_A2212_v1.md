---
author: Yin
---

# Independent review of the series test for affiliated identities

## Finding

At 2026-12-29T04:40 UTC I independently checked the entire statement and argument of [C2246 v1](../../claims/Yin_C_A2246_v1.md#decision-initial) through the initial decision dated 2026-12-29T04:33 UTC (Git blob `441ab75da04bc12a1ce3662027601463ec0d1425`).
I worked in a separate context, took no part in development and received the proposal and its named inputs without proposer discussion or earlier findings on this proof.
I found no gap in the comparison, the order-free implication, the growth estimates or the exclusions for positive matrix sizes.
These results restrict possible examples for the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), which asks about the logarithm omitting zero.
The comparison uses the full logarithm, and this review makes no completion finding.

### The two evaluations

Finite support below each height and one defect bound give finitely many contributing pairs below any fixed height.
Thus the linear lower bound on the collected powers justifies both geometric identities.
Polynomial norm growth gives the norm series at every \(0\le r<1\).
The differentiated logarithm series for \(W^*W\) converges locally uniformly there, since \(W=I-rV\) remains locally boundedly invertible.
Cyclicity gives the claimed derivative, and only finitely many traces of positive powers survive because the identity has height zero.
C1504 (2) therefore gives a finite lower bound at \(r=1\).
Boundedness gives the upper bound, so the kernel is zero and the inverse has integrable positive logarithm by polar decomposition and equality of the two support traces.

For sums and products the two discarded singular parts bound the error rank even for rectangular factors.
At thresholds \(2r\) and \(r^2\), respectively, the resulting bounds control both the integral of the tail in logarithmic scale and the threshold logarithm times the tail mass.
This proves uniform integrability through each fixed expression.
In \((I-V)^l E_N\) there are only \(l+1\) powers after collection, giving \(O(N^{d-l})\) in norm.
Multiplication by the fixed inverse power gives convergence in measure with this tail control.
Divisibility at one makes \(S_N\) polynomial, and the formal error has height at least \(alN-b+v((I-V)^{-1}_{\rm s})-D\).
The finite product differences preserve convergence in each evaluation.

Reversing the order puts any column reaching row \(x\) through a displacement of height greater than \(h\) after the column at \(x\).
Other types at \(x\) miss that identity coordinate.
Scaling the stacked matrix by \(1/c\) to a contraction leaves distances at least \(1/c\), and the lower block ensures injectivity.
C1414 (1) cancels the scale with the summed trace.
Decreasing the regularization to zero and then using upper semicontinuity on the polynomial approximants proves (5).
Right translation preserves the law after reversing or breaking ties with independent priorities.
In the action example \(\rho(y^{-1})\) preserves the strict decrease from \(0\) to \(\rho(x^{-1})(0)\), as needed for the stated orientation.

For formal zero, Fourier truncation of a bounded multiplier gives uniformly bounded trace square norms and hence tails \(O(r^{-2})\).
The resulting inequality extends to the bounded partial inverse on a nonzero compact spectral band, where the residual identity minus a projection has full logarithm \(-\infty\).
Conversely the defect margin in the cutoff leaves the translated tail strictly above \(h\).
Testing the derivative in directions \(1,i\) at the identity forces both parts of the specified coefficient to vanish.

### Abelian cosets

On each lattice the height is additive.
Even for dense image, the finite positive increments in one denominator give a locally finite expansion over the fraction field of the zero-height subgroup.
For \(J\le H\), distinct cosets of \(J\cap H_0\) remain distinct modulo \(H_0\).
Changing representatives only transfers a monomial to the coefficient.
C2041, part 1, applied to a singleton disjoint from all other cosets proves the separation needed to define the functional at \(y\).
In a transfer from \(Jt\subseteq Hs\), the slice on \(H_0y\) comes from at most one coset of \(J\cap H_0\).
It agrees with the smaller slice if \(y\in Jt\) and is killed by the functional otherwise.
This also handles intermediate fractions with ties in their denominators.
For the original unique minima the slices are finite and the functional reads the ordinary coefficient.
Left multiplication by \(AC=CA\) leaves just one inverse per term on each side.
Conjugation preserves height by homogeneity and bounded defect, so the expansions and subsequent formal cancellation apply for every \(\lambda\).

### Growth and exclusions

With \(l=n+m\) and \(H\) the nonnegative part of the minimum, (10) bounds the sum of exponents by \(O(l+H)\) before expansion into letters, using the supports of the collected powers.
There are \(O(l)\) slots, so even counting all weak compositions and all matrix paths costs at most exponentially many terms in \(l+H\).
Padding by identities before clearing denominators puts both nonzero coefficient matrices over the same polynomial ring with the same multiplier.
Degrees add at most linearly in the number of letters, and the coefficient sums are submultiplicative at every embedding.
For binomials the exponents contribute only labels, so the degree is \(O(l)\) and counting compositions costs \(O(l(1+\log(1+H/l)))\) in the logarithm.
Cyclotomic factors divide binomials in the same nonzero-height generator, and repetition permits higher poles.

A transcendental multiplier shifts degree by \(nm\), impossible for the binomial bound along \(n=m\).
For an algebraic multiplier oriented to have modulus greater than one, the integer norm of the nonzero coefficient on the right gives \(nm\log|\lambda|\le [k:\mathbb Q]\log M\).
These estimates yield (8) and (9) with constants independent of both powers, since (10) already bounds negative minima below by \(-O(l)\).

A series inverse gives (16) directly.
For a translated subgroup factor the least relative part on a minimizing coset survives by injectivity, and conversion to and from relative height costs at most two defects.
For a right invariant preorder with tie subgroup \(H\), all labels no later than \(z\) have height at most \(\phi(z)+h+D\).
Hence the first product class exists before collection and involves only the first class of the left factor.
Its right labels are exactly the support in \(x^{-1}Hxy\), a finite nonempty restriction.
Injectivity prevents cancellation of the whole class, giving the stated constant by comparison with \(x\) times a minimum label.
In scalar size a failed injection for \(P_0=a x\) gives a nonzero finite vector killed by \(a\in\mathbb CH\) after translating and restricting to one right coset.
Faithfulness puts the nullity strictly between zero and one.
When \(G\) is torsion-free this supplies the hypothesis of C1114 for a torsion-free divergence example, possibly on another group.

Fixing \(m\) with \(cm-C>K\) contradicts (16) as \(n\) grows.
Under (4) the affiliated units ensure nonvanishing of every product.
In the order-free application, (6) transfers the identity and (16) propagates the required nonvanishing from each \(Q_{\rm s}^m\).
If \(Q\) is a group-ring matrix invertible in the affiliated algebra, its powers are the same nonzero finite matrices in both evaluations.

I checked the cited HK26 conventions against the recorded source inspection and verified the coefficient extension directly.
I found no missing substantive source input.
I used the four fixed Claims at the interfaces below without repeating their complete dependency chains or the original literature audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2246_v1.md#statement) | Both evaluations, order hypotheses and examples, abelian fractions, power estimates and all exclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2246_v1.md#argument) | Entire proof through (16), including both zero tests, coset transfers, arithmetic and nonvanishing. |
| [Finding](#finding) | [HK26, Yin U001](../literature/HK26/Yin_U001.md#hk26-u001) | Definition 2.6 and Section 4 conventions, defect and local finiteness for complex matrix coefficients. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Measure continuity and (2) with positive logarithm tail control and summed traces. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Formula (1) for the scaled injective stack and reversed invariant order with column types. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Part 1 for right cosets in a torsion-free group, singleton separation and transfers on actual intersections. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional integral matrix divergence from a nonintegral complex rank on the torsion-free tie subgroup. |
