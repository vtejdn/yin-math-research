---
author: Yin
---

# Universal group-ring contractions for first cohomology

## Finding

At 2026-12-20T09:40 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A0917_v1.md#statement) and [argument](../../claims/Yin_C_A0917_v1.md#argument) of C917 v1 as submitted in the [initial decision](../../claims/Yin_C_A0917_v1.md#decision-initial) of 2026-12-20T09:36 UTC.
I had no role in proof development and received the fixed proposal, its mathematical inputs, the applicable rules and the scope of the human request.
I received no earlier verdict on C917, proposer discussion or defense.
I checked the relevant argument of C916 v2 directly while its initial decision was open and consulted earlier reviews of underlying inputs only for their applicable interfaces.

**The argument establishes the statement in full.**
The sequence is common to all the specified data over the weighted alphabet for fixed \(l,k\).
The convergence assertions hold for each such choice of data and give no uniform rate over the representations or cocycles.
The weak law and actual rank assertion concern the normalized harmonic representative \(a\).
For \(b\) the asserted conclusion concerns the diverging thresholds in (2) and (3).
This review makes no Task completion judgment or integrality deduction for arbitrary group-ring matrices.

### Harmonic coordinates and the limiting law

I checked [C916 v2](../../claims/Yin_C_A0916_v2.md#argument) from the weighted cocycle equations through the central support bound.
Vanishing on words equal to the identity gives precisely descent by the [one-sided word rule](../../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix).
The range of the inner column on affiliated inputs is its entire final projection module by the [relative inverse](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Symmetry changes the adjoint inner column applied to cocycle data into minus twice their weighted mean.
Thus the polar factor of the orthogonal remainder gives \(a\) with weighted Gram matrix \(q\), and the right kernel of the orthogonal remainder is exactly the inner part.
For the whole harmonic projection the support is the projection itself.
Finite generation implies countability, and the degree-one identification in [PT11, Theorem 2.2 and Remark 2.3](../literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology) applies with the canonical regular trace, including finite groups where averaging kills cohomology.

Conditioning before the later increment eliminates the cross terms in both covariances.
Symmetry reverses the conjugations in the second map.
The fixed space of the averaged conjugations on bounded inputs consists of the center by the squared differences and generation.
Cesàro convergence in \(L^2\), the uniform bounds from the first step and the [first-pair expansion](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) therefore give the two limiting recursions with \(\gamma=(k/l)\beta\).
The order-zero input projection is permissible since every coefficient vanishes off \(q\) on the right.
I checked the scalar transform in C916 against \(X=1-t\gamma X/(1+tX)\) and the mass on the positive half-line \(\min(1,\gamma)\), including \(\gamma=0,1\).
The common compact support for fixed data follows from the covariance bounds and the Catalan recursion.
Pairing the two supports of a rectangular operator with each central projection bounds its summed center-valued rank by both the output size and the center-valued size of the allowed input projection.

### The same finite matrices for every group

A complete free cancellation gives a noncrossing matching and an innermost matching pair can always be cancelled.
Each allowed matching counts \(m^r\) assignments, with pairwise intersections of size at most \(m^{r-1}\) since a distinct matching identifies at least two blocks.
The sum of pairwise intersection sizes bounds the excess over the union, even with multiple overlaps.
There are at most \(4^r\) matchings, giving the stated \(16^r/m\) bound.
Odd words have zero trace in the free group.
Each partial translation on the finite ball is an injection with equally many missing arguments and values, and the inverse permutation extends the inverse translation there.
Suffixes stay in the ball up to length \(2n\), so every nonempty reduced word of that length or shorter moves the identity.
The regular action of the resulting finite group then gives trace zero for every such word, even if its permutation on the ball fixes other points.

Equal path labels are required within a pair, and different pairs sum independently, even when they happen to have identical labels.
Each endpoint sum is consequently \(p_n(g)\), including possible returns to the identity where both operator coefficients vanish.
Since \(p(s)a(s)^*a(s)\le q\), a path of length \(n\) gives the claimed row norm bound independently of \(d\).
The trace of a product on the output side, normalized by \(l\), has absolute value at most the product of the block norms.
The stated term count and error thus choose one \(m_n\) for both families and all \(r\le n\), before forming the finite group of order \(N_n\).
No information about relations or subsequent thresholds enters that choice.

### The cutoff and the two normalizations

For \(u(Y_n)\) the two circular covariance maps send their respective identities to operators bounded by \(4k/l\) and \(4\) times the output and input identities.
The circular squared norm bound \(16k\) follows.
At \(R=8k\), the finite tail has limit superior at most \((1/(4k))^r\) for every fixed \(r\), which proves (6).
For the harmonic derivative the higher moment bounds give uniform integrability of each fixed power and tightness.
Any weak limit has the moments of the compact mixture and hence its support bound by testing high powers, so the weak limit is unique.

The path coefficient norm sum bounds every unitary evaluation.
The continuous scalar cutoff on \([0,L_n^2]\) admits real polynomial approximation there, and multiplication by \(\sqrt t\) costs at most \(L_n\) in the error.
Thus \(\|X_n\|\le (R+1/n)/(R+1)\) in the full norm.
The last factor \(Y_n\) has zero augmentation, so the product rule annihilates the derivative of the left multiplier exactly.
The high spectral part of the change in (7) has output rank bounded by (6).
On the low part the norm error \(1/(nL_n)\) multiplies a family bounded in measure.
The resulting difference tends to zero in measure, so the two shifted tail comparisons give the same weak law at all positive continuity thresholds, with total probability one.

Changing the divisor from \(lN_n\) to \(kN_n\) multiplies positive mass by \(l/k\).
For \(t_n=o(\sqrt n)\) positive, the rescaled threshold eventually lies below every fixed positive continuity threshold.
Decreasing the latter to zero gives \((l/k)\tau(\min(1,\gamma))=\tau(\min(l/k,\beta))\).
The central rank cap from the right support \(I_{kN_n}\otimes q\) gives the reverse inequality even for actual rank.

### Affiliated coefficients and self-adjoint tests

The [rank cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) apply at each size since polar decomposition equates the two summed support traces and every error rank is divided by the same \(kN\).
In (4) both representations of the full unit ball are contractive.
Cutting the two inner terms at half the threshold costs at most the corresponding tails of \(T\) with multiplicities \(1\) and \(l/k\).
The harmonic product still has right support under \(I_{kN}\otimes q\).
This gives a uniform upper bound in the limit.
For \(X_n\) the right inner term vanishes and \(HH^\dagger=q\) recovers \(A_n\).
After cutting at \(s_n,s_n,L\), the bounded product has norm at most \(2Ls_n\), and the inverse error costs at most the indicated summed tail with the \(kN_n\) copies cancelled.
For fixed \(L\) the threshold \(2Ls_n\) still satisfies (8), while \(s_n\to\infty\) discards the inner error.
Only then is \(L\) increased, which removes the affiliated inverse tail even without an inverse norm bound.
This includes \(q=0\).
The increasing choice \(n^{1/4}\) suffices for the monotone supremum in (2).

In square sizes, path reversal with inversion is a probability-preserving bijection and exchanging the two block indices while adjointing every matrix preserves the mixed moment estimates.
The real polynomial gives the same left cutoff formula on \(Y_n^*\).
This checks the two derivatives separately without assuming that the derivation respects adjoints.
The doubled output products are block diagonal, and doubling the divisor gives the required averages for laws, tails and ranks.
Finally the aspect-ratio function is Lipschitz, so its rational values determine it, and its right derivative gives the strict upper tail even at atoms.
The total mass fixes the atom at zero and the cap \(d\) yields the full dimension for \(l/k\ge d\).

### Sources

The cited inputs suffice at the indicated scope.
I checked [NS06, Definition 11.22 and Example 11.23](../../literature/pdf/NS06.pdf#page=204) with [U003](../literature/NS06/Yin_U003.md#inspected-passages) for the two unit opposite-adjoint cumulants and free mixed vanishing.
Polynomial approximation on compact intervals and uniqueness of the compact law agree with [NS06, Remarks 1.9(1)](../../literature/pdf/NS06.pdf#page=25) and [8.2(1)](../../literature/pdf/NS06.pdf#page=133), with the varying supports handled by truncation above.
I checked [AP18, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) and [Proposition 9.1.6](../../literature/pdf/AP18.pdf#page=148) for the tracial expectation and its central trace property.
I used the recorded PT11 inspection and checked the relevant coverage of [R795](Yin_R_A0795_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R831](Yin_R_A0831_v1.md#finding) and [R718](Yin_R_A0718_v1.md#finding) for the word rule, relative inverses, pairings and rank cuts.
I accepted these source interfaces without independently auditing the original external proofs.
[C915](../../claims/Yin_C_A0915_v1.md#decision-reviewed-central-escape) supplies a comparison only, since its two actions coincide.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v1 statement](../../claims/Yin_C_A0917_v1.md#statement) | All groups, tracial representations, finite affiliated rows, aspects, thresholds, universal inputs, harmonic laws and ranks, square restriction and canonical Betti conclusion. |
| [Finding](#finding) | [C917 v1 argument](../../claims/Yin_C_A0917_v1.md#argument) | Whole proof of (1) through (8), including the exact short traces, common size choices, both cutoff estimates, restored coefficients and aspect inversion. |
| [Finding](#finding) | [C916 v2 statement](../../claims/Yin_C_A0916_v2.md#statement) | Decomposition, regular harmonic projection with canonical trace, rectangular law and positive mass. |
| [Finding](#finding) | [C916 v2 argument](../../claims/Yin_C_A0916_v2.md#argument) | Harmonic quotient, polar supports, both covariance recursions, transform, central bound and canonical dimension at their uses in C917. |
| [Finding](#finding) | [NS06 U003](../literature/NS06/Yin_U003.md#inspected-passages) | Free circular normalization and mixed moments. |
| [Finding](#finding) | [C766 v1](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail comparisons extended size by size with the common divisor. |
| [Finding](#finding) | [C915 v1](../../claims/Yin_C_A0915_v1.md#decision-reviewed-central-escape) | Comparison of actions and test domains only. |
