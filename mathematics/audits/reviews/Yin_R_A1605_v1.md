---
author: Yin
---
# Determinants, finite relations and inner inverses for the sampled graph in C1645

## Finding

At 2026-12-24T11:49 UTC I independently reviewed the full [C1645 v1 proposal](../../claims/Yin_C_A1645_v1.md#decision-initial) of 2026-12-24T11:47 UTC for Yin.
I worked in an isolated agent context and took no part in proof development.
I read the fixed submission and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on this submission.
The argument establishes (1)–(5) and the additional conclusions under their stated hypotheses.
In particular (2) retains the integral coefficient hypothesis of (1).
No mathematical correction is required.

### Cutting and the logarithmic bounds

The deterministic group-ring operator is bounded and covariant, and both marginal laws in C1632 have the specified trivial background before adding independent priorities.
The coupling need only be stationary.
The restrictions \(B\) and \(B^*\) are injective on their respective sampled spaces, so every original finite component has equally many inputs and outputs and an invertible block.
Deleting input neighbors of the designated output vertices isolates those vertices and leaves the rest inside finite components of the cut graph.
Each designated output sends at most \(D\) units to inputs, giving the stated density bound even when several outputs send to the same input.
Keeping all outputs preserves injectivity on the reduced domain.

A surviving block with inputs can now be rectangular.
Full column rank makes its integral Gram determinant at least one, so its total negative logarithmic cost is at most its positive cost.
Equal redistribution over its inputs gives this inequality at each recipient.
The transport identity applies separately to the two nonnegative costs, and the positive cost has finite expectation by the common norm bound.
Blocks consisting only of outputs contribute nothing.

On the ambient input space the difference is supported on the removed selected columns, giving the claimed trace square bound.
The Gram operators thus converge in trace square norm by uniform boundedness, and telescoping powers gives convergence of their moments even on separate extensions of the same original law.
Polynomial approximation and the continuous square root yield weak convergence of the singular laws.
The increase in zero mass is exactly the density removed, so weak convergence persists after dropping the zero atoms.
For each fixed \(a\in(0,1)\) the truncated logarithmic integral of the limit is therefore nonnegative.
Decreasing \(a\) to zero is justified by monotone convergence after subtracting the integrand from a common upper bound.
This proves the sign needed for C1632 (2), including the vacuous zero-rank case.

The factor two in C1632 (1) converts the logarithm of \(|PE|\) to that of \(EPE\) on \(E\).
At a root with selection probability \(p=P_{ii}>0\), Jensen's inequality gives an expected contribution of at least \(-p\log p\), and a root with \(p=0\) contributes zero.
The all-zero pattern formula on every finite set gives the complementary determinantal law.
Complementing preserves the past information and interchanges the two conditional probabilities, so the two entropy bounds average to \(H(p)/2\) per input, and likewise on outputs.
A nonintegral sum of diagonal probabilities forces at least one strictly interior probability.

For (2) the product bound and the upper bound \(L\) on the other \(l-1\) singular values exclude every block of size \(l\le k\) from the open interval, including equality at the threshold.
The remaining negative cost is at most \(l\log L\) per block, hence at most \(\log L\) per input after redistribution.
The order \(b_T\le b_B\) also holds for open initial intervals by left limits.
Integrating the superlevel sets of the truncated negative logarithm gives the same estimate for \(T\), including \(k=1\).
Tightness makes the finite sum of tails uniformly small, and a smaller closed threshold is contained in the open interval of (2).

### Finite relations and finite right sides

Density of \(QF:F\to Q\) makes its adjoint \(FQ:Q\to F\) injective.
Thus solving on sampled rows recovers equality in the full range space.
Each good omitted column \(i\) meets only finitely many selected rows, all in finite blocks.
Solving on those blocks gives \(w\) supported on finitely many selected inputs, so \(\delta_i-w\) is a finite relation projecting to that omitted coordinate.
The closure of the projected relation space consequently contains the coordinate space of good omissions.
Polar decomposition in the covariant algebra bounds the dimension of this image closure by the dimension of the deterministic closed span of finite relations.
Subtracting from \(n-r\) gives the first inequality of (3).
Every bad omission receives at least one unit when selected rows in infinite components send one to each omitted neighbor, at cost at most \(D\) per such row.
Exchanging the sides gives the adjoint statement.

With finite components the resulting zero dimension difference implies equality by faithfulness.
On the same event, any finitely supported data on selected rows meet only finitely many invertible blocks.
Their finite selected preimage is unique by injectivity of \(B\), and its full image is the unique vector in \(Q\ell^2\) with those selected coordinates.
This gives both basis assertions and (4) simultaneously for all data, since the finite blocks and injectivity are fixed on that event.
For integral coefficients the finite inverses are rational, and each finite column set meets only finitely many rows, so rational elimination spans its complex relation space.

### Uniform size bound and division closure

Under the common size bound each inverse entry is a measurable function of a finite component drawn from finitely many coefficient matrices up to ordering.
Paths of bounded length use a fixed finite set of displacements and their inverses.
Together these facts give a uniformly bounded covariant inverse field extended by zero, with fixed finite propagation.
The preimage identity on finite vectors extends by continuity, and expectation preserves \(TWT=T\) because \(T\) is deterministic.
The expected operator commutes with translations and has finite propagation, hence has group-ring entries.
The idempotent \(VT\) has kernel \(\ker T\) and acts identically on its closed range.
Its off-diagonal block has trace zero by traciality, and the range projection has trace \(r\) by polar decomposition.
Consistency of the finite coefficient system for \(TVT=T\) descends to the field generated by the coefficients via row reduction.
When \(Q=I\), solving for each output root and translating indeed gives a right inverse without a uniform block bound, with the left inverse conclusion for \(P=I\) by adjunction.

Relative to the range of \(J=I-VT\) and its orthogonal complement, \(JJ^*\) has diagonal blocks \(I+XX^*,0\) and zero off-diagonal blocks.
The denominator has diagonal blocks \(I+XX^*,I+X^*X\) and zero off-diagonal blocks, giving exactly the kernel projection.
In the original group-ring coordinates, minimizing the denominator's quadratic form over an eliminated coordinate leaves a lower bound by the squared norm of the remaining coordinates.
Thus each scalar pivot has a bounded inverse in the affiliated algebra, and successive elimination uses only ring operations and inversions allowed in the division closure.

### Source scope

I checked the cited sampling, pattern and trace interfaces in C1632, C1631 and C1414 against their arguments and the applicable scopes of [R1592](Yin_R_A1592_v1.md#finding), [R1591](Yin_R_A1591_v1.md#finding) and [R1372](Yin_R_A1372_v1.md#finding).
The [C519 comparison](../../claims/Yin_C_A0519_v1.md#definition-of-the-random-graph) concerns stationary finite partitions of a quotient graph defined by central supports and supplies no premise here.
I found no missing substantive source for the deductions in C1645.
This review covers the claim and its cited interfaces only, with no new audit of external proofs or assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1645_v1.md#statement) | All hypotheses and conclusions (1)–(5), uniform integrability, adjoints, simultaneous basis properties, rationality, coefficient field and division closure. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1645_v1.md#argument) | Whole proof, including deletion and transport, logarithmic limits, entropy constants, component inversion, dimension comparisons, expectation, one-sided inverses and elimination. |
| [Finding](#finding) | [C1632](../../claims/Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction, trace equality, marginal entropy cost, sampled injectivity and density, and positive singular count order for arbitrary stationary couplings. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite all-zero patterns, complementary sampling and the conditional entropy convention. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Faithful summed root trace, covariant projections and invariant nonnegative transports. |
