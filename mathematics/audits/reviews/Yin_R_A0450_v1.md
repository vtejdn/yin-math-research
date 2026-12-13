---
author: Yin
---

# Independent review of rank distance for sampled powers on Chen's group

## Finding

At 2026-12-13T22:40 UTC I independently reviewed for Yin the [candidate of 2026-12-13T22:37](../../claims/Yin_C_A0507_v1.md#decision-initial) with unfiltered Git blob hash `2c4554757d137d38eaf1ffec057fa245bb317b0d`.
I received the fixed candidate and the review assignment in a separate agent context and took no part in developing the argument.
I formed my findings from the candidate, the question and the mathematical inputs before consulting the earlier reviews of those inputs.
I received no development dialogue, proposer defense or prior verdict on C507.

The [whole argument](../../claims/Yin_C_A0507_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0507_v1.md#statement), with \(l\) the integer truncation index in (5)–(6).
The result excludes rank approximation of these sampled powers by the indicated rings.
The [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) concerns integral matrices themselves and remains outside this finding.

### The two comparisons

In both applications of C421 take \(B=U(A)\), invariant under the action, and use the trivial normal subgroup.
For the first comparison the ambient group is \(\Gamma\) in the class \(\mathcal A\) of C411, the tested subgroup is \(H\), and \(P\) belongs to the matrix algebra over \(A[H]\) because \(H\) acts trivially.
The input need not belong to \(B[H]\).
For the second comparison the ambient group is \(H\), itself amenable, and the input \(\mathbf1_E I_n\) is over \(\mathcal N(H)\).
The smaller trial ring here is \(E_H\).
In each comparison the complete projection lattices admit maximizers by the monotone continuity and supermodularity argument of C417.
For each fixed input every trial has slope in \([-n,0]\), so equality of the maxima almost everywhere gives equality everywhere in \(0<t<1\).

On the finitely generated free abelian subgroup supporting a matrix of fractions, the nonzero denominators and a nonzero minor of largest order vanish only on Haar null sets.
Thus each projection over the fraction field has constant rank almost everywhere, including the zero projection.
Distinct scalar fractions have rank distance one, so rank closure adds no scalars to the field.
At \(t=a\) the smaller objective is zero for every trial when \(0<a<1\).
The event projection is central in the matrix algebra over \(A[H]\), which suffices after the first comparison.
The resulting upper bounds for \(E\) and its complement sum to \(\operatorname{tr}R\), forcing equality separately in (7).
The null and conull cases follow directly.

### Countable partitions

For \(Q\) over \(B[H]\) regularity puts every \(P_i\wedge Q\) over that ring.
Reducing the meet by the orthogonal central event projections and applying (7) gives the weighted sum in the proof.
For fixed \(Q\), the union of the group Fourier supports of its entries and the countably many indicators is countable by square summability.
The subgroup it generates is countable, and the coefficient entries together with all entries of the \(P_i\) generate a tracial algebra with separable trace Hilbert space.
The trace-preserving expectation onto the resulting tensor product fixes the listed elements by equality of Fourier coefficients.
In this representation \(Q\) is a measurable field of projections, and the decreasing powers of \(Q P_i Q\) compute the meets both in the algebra and in almost every fiber.
Countability permits one common full-measure set for these equalities.
The sum of the weighted traces is bounded by \(n\), so integrating the pointwise bound by the supremum over constant projections is valid.

Modularity of trace bounds the change of each intersection trace along nested projections by the change of their traces.
The weighted objective therefore retains monotone continuity and supermodularity.
The loss at a finite join is at most the sum of the losses, so taking the decreasing limit of tail joins with summable losses attains the supremum over \(A\).
That constant projection is also a trial over \(B[H]\), giving the converse bound in (1).
If \(Pv=Qv\), then this common value lies in both ranges and the remainder of \(v\) lies in both kernels.
The dimension formula for the two ranges consequently gives (2) at \(t=1/2\).

### Affiliated graphs and couplings

Write \(C_T=\binom{I}{T}\) and let \(e\) project onto the kernel of \(T-S\) in the affiliated ring.
The first coordinate is a left inverse of \(C_T\), so its right support is \(I\) and its left support has trace \(k\).
Relative inversion identifies the range module with the module of the left support.
The two graph modules intersect in the image of \(C_T e\), since equality of the first coordinates forces a common column killed by \(T-S\).
The right support of \(C_T e\) is \(e\), again by the first coordinate, so the meet has trace \(k-d(T,S)\).
This proves (8) with the summed diagonal trace and covers unbounded affiliated competitors.

The graph of \(X\) reduces on every event to the graph of \(T_i\).
Every graph trial over \(\mathcal B\) is a projection trial in (2), and for every constant projection \(Q\) the two marginals and the triangle inequality give
\[
  \sum_i p_i d(P_{T_i},Q)\ \ge\ \tfrac12\sum_{i,j}\gamma_{ij}d(P_{T_i},P_{T_j})
  =\sum_{i,j}\gamma_{ij}d(T_i,T_j).
\]
The graph distance on the left of (2) is \(2d(X,Y)\) for the trial \(P_Y\), giving the factor in (3).
Positivity of every weight makes the product coupling detect any two different values.
For \(p_a\ge1/2\), the prescribed coupling pairs every other mass with \(a\) in each direction and leaves precisely \(2p_a-1\) on the diagonal.
Its bound equals the distance to \(T_a\), including at equality and for a one-part partition.

### Sampling and source scope

Chen's semidirect product contains the direct sum of the infinite cyclic groups as the base of its shift subgroup.
The successive abelian factors give solvability, and the trace on this base gives product Haar measure.
There are no ties almost surely, so symmetry gives the tail \(1/(j+1)\) and mass \(1/(i(i+1))\) at \(i\ge1\).
The tail tends to zero and has divergent sum.
Each power is injective, and the events exhaust the identity, so the sampled contraction has zero kernel.
Since \(D\) is boundedly invertible and has positive spectral mass below one, \(0<\operatorname{tr}(-\log D)<\infty\).
Integrating \(-\log\) against the spectral measure gives \(\operatorname{tr}(-\log X)=\operatorname{tr}(-\log D)\sum_{i\ge1}1/(i+1)=+\infty\), hence determinant zero under either convention.

For distinct exponents the difference of the powers has support \(\mathbf1_{(0,1)}(D)\), of trace \(m\).
The exponent one retains mass \(1/2\) under every integer truncation \(l\ge2\), and the powers change only on the tail of mass \(1/(l+1)\).
These give both minima and the last distance in (6).
The product group ring is contained in the algebraic crossed product, and the larger ring is regular and rank closed, so the lower bound passes to the stated smaller rings.
For the optional example the summable inverse in C463 gives bounded invertibility and \(\operatorname{tr}\log|B|=\log(2/3)<0\) forces positive mass below one.

I found no missing substantive source input at this scope.
I checked the uses of C411, C417 and C421 against [R353](Yin_R_A0353_v1.md#amenable-actions), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R363](Yin_R_A0363_v1.md#crossed-product-filtrations), respectively.
I used the cited Chen source inspection for the group construction and checked the sampling calculation of L98 directly.
I relied on [R405](Yin_R_A0405_v1.md#finding) for the example under the external hypotheses of C463.
I did not re-audit the external proofs, run the graph search or review the other proposals in L98.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate decision](../../claims/Yin_C_A0507_v1.md#decision-initial) | Fixed candidate and its declared argument, dependencies and support. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0507_v1.md#statement) | All three parts, the ring and trace conventions, integer truncations, optional example and limits of the exclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0507_v1.md#argument) | Whole proof of (1)–(8), including both comparisons, attainment, countable fiber reduction, affiliated graphs, couplings and the determinant calculation. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | The hierarchy starting at the trivial group and inclusion of amenable groups. |
| [Finding](#finding) | [C421](../../claims/Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Both comparisons with trivial normal subgroup, their distinct ambient inputs and the tracial projection arguments. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix relative inverses, complete projection lattices, optimization and the torsion-free abelian fraction field. |
| [Finding](#finding) | [Che26](../literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) | The solvable group and the embedded free abelian base of the shift subgroup. |
| [Finding](#finding) | [L98](../../ledger/Yin_L_A0098_v1.md#what-a-random-exponent-realizes) | The stopping rule, bounded powers, zero kernel and divergent logarithmic integral. |
| [Finding](#finding) | [C463](../../claims/Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) | Torsion-free example with summable inverse and determinant two thirds under its cited external inputs. |
