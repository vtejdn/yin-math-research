---
author: Yin
---
# Approximate kernel ranks and the positive singular spectrum

## Finding

At 2026-12-23T20:35 UTC I independently inspected for Yin the [initial proposal of C1475 v1](../../claims/Yin_C_A1475_v1.md#decision-initial) dated 2026-12-23T20:33 UTC.
I had no role in its development.
In an isolated context I read the fixed statement and proof, the mathematical inputs at their uses and the applicable rules.
I formed my findings before consulting the relevant review evidence for established prerequisites.
I received no development discussion, defense or earlier review of this proposal.

I find the rank assertion and both estimates in (2) proved with the stated effective uniformity.
I checked the finite inequalities used from [C1474 v1](../../claims/Yin_C_A1474_v1.md#statement) directly in its initial argument dated 2026-12-23T20:30 UTC.
This finding covers their use here and leaves the other conclusions of C1474 and Task completion outside its scope.

### The two ranks

The ideal of elements with \(s\)-rank zero is stable under adjoints.
Changing entries by elements of this ideal changes neither rank, since each single-entry difference factors through a scalar of zero rank for both.
The sum of squares inequality gives a proper involution in every matrix size over the kernel ring \(B\), by applying it to each column.
The inverse equations give the range projections, and a strict inclusion of their principal ideals costs at least \(1/d\) by additivity on orthogonal projections.
This justifies finite length using only the kernel grid.

Lifts of the same quotient label differ by a unit of \(B\), so the conjugations and factors from word lifts define an abstract crossed product and a unital map to the rank quotient.
The two pulled-back ranks need no faithfulness on the crossed product.
The equivalences of C1436 give a homogeneous unit in the minimal corner for each label in the stabilizer of the chosen block.
The common rank \(c\) of its identity is positive, so division by \(c\) normalizes both ranks on all rectangular matrices there.

For any tuple in the stabilizer, the signs kill every relation and give an ordered free abelian image, nonzero for a nontrivial subgroup.
Each homogeneous corner term labeled by an element of the tuple subgroup can be written with a tuple word by incorporating the change of lift in its coefficient.
Changing the compression lifts and changing back inserts \(p\) on both sides of each homogeneous term, preserving it.
Thus (3) gives error at most \(n|(P+S)\setminus P|/(c|P|)\) in the normalized rank per site.
With a cyclic interval of length \(k\) fixed, the transverse compression has vanishing relative boundary even with column count \(kn\), including the singleton box in transverse rank zero.
Both compressions use the same tuple.
The remaining relative boundary is at most \(2\max_{\sigma\in S}|\eta(\sigma)|/k\) in the transverse limit for a surjection \(\eta:\Gamma\to\mathbb Z\).
The blocks for a polynomial in the cyclic lift \(t\) are \(\operatorname{Ad}_t^i(C_{j-i})\), exactly C814 (3).
Only the lower rank needs this property.
The only finitely generated subgroup with finite abelianization is trivial, and elimination over \(F\) gives the common integral rank there.
C814 therefore gives equality and integrality on the corner.
The two coordinate factorizations on each orbit preserve both ranks, and orthogonal orbit sums give their sum with weights \(c\in d^{-1}\mathbb Z\), as required in (4).

### Extraction and realization

The sign, word and validity conditions depend on finite choices at each test.
The remaining inequalities are rational linear after the finite grid disjunctions.
Failure of (5) is closed, so a diagonal limit of failures with errors \(1/j\) would satisfy the exact conditions while contradicting (4).
Finite feasibility thus gives a terminating search.
In condition 2 one can impose the grid on \(s\) and the equality \(h=s\).
For a kernel matrix \(Z\), C399 v4 (8) at the identity for \(ZZ^\dagger\) gives the difference of two nullities.
The column counts are integers, so the two rank errors cost at most \(2\delta<\eta\) in the grid condition.
Graph equations for a rectangular inverse use the initial support condition and the normal equation with separate auxiliary columns.
They introduce only sums, products, adjoints and integer coordinate matrices, hence preserve the specified coefficient syntax, including the integral case.
On the actual pattern all required graph tests are used.
The assignment \(h=s=r\) obeys the remaining conditions by ordinary cyclic compression, also when a used loss is infinite.

For finite loss, C516 bounds both logarithmic parts of each tested kernel expression.
The arithmetic estimates of C1440 bound the positive part of every polynomial matrix needed, including individual discarded block columns.
Neither argument here requires a denominator on all kernel ranks.
For C1474 the preimage of the cyclic kernel is normal in the preimage of the tuple subgroup, and all kernel coefficients belong to its affiliated algebra.
The row compression and the comparison on the reached columns use the same blocks as (3).
The subgroup diagonal traces agree with the group traces, and the bounded row cutoffs lose at most their trace defects in each spectral tail, justifying passage to the affiliated sections.
After division by \(2A\) the upper comparison is exact.
Subtracting discarded block columns costs at most \(n+(D+n)/A\) per block column.

For the product inequality the congruence by \(W=(I+e^{2A}UU^*)^{-1/2}\) subtracts \(\Phi(U;e^{2A})\) from the logarithmic trace.
Since \(W^2\le I\) and \(e^A WU\) is a contraction, comparison on the two Gram matrices bounds the remaining trace by \(\Phi(V;1)\) for the other factor \(V\).
Taking adjoints gives the opposite product bound.
The triangular lower bound follows from the two constant levels of [C1425 (5)](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets), and diagonal additivity is exact.
Writing \(B_0=1+\sum_{T\ {\rm used}} L_-(T)\), the size, normalization, domination, kernel agreement and individual product errors are at most
\[
                 \frac{C_0 B_0+M}{C B_0}\le\frac{C_0+M}{C}.
\]
There are at most \(M\) discarded columns of blocks, so the stated choice of \(C\) covers all relaxed inequalities as well as the compact bounds.
Even if the grid is tested separately on both coordinates, one may take the dimension bound \(M\ge2\), leaving error less than \(\eta/3\) in addition to the \(2\delta\) from the graph tests.

The regularization differs from the positive part of \(A+\log t\) by at most \(\tfrac12\log 2\) per positive singular value.
Thus (5) and the bound on \(L_+(X)\) give \(r_X-n_X(e^{-A})<\varepsilon/2\), counting an atom at the threshold in the omitted mass.
For \(u\ge A\) the tail \(n_X(e^{-u})\) can only increase, so the integrand in C1473 vanishes there.
It is bounded by \(n\) elsewhere and is identically zero when \(r_X\le\varepsilon\).
This yields the partial loss estimate without a conclusion on the logarithm of the omitted mass.

### Sources and limits

The cited interfaces cover the mathematical inputs used here.
I found no missing substantive source, and relied on established prerequisites at their stated scopes without re-auditing their external proofs.
The full loss comparison quoted from C1440 retains its whole-kernel denominator hypothesis.
The effectiveness assertion concerns construction of the tests, with no decision procedure for membership in a given kernel required.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1475 statement](../../claims/Yin_C_A1475_v1.md#statement) | All quantifiers, approximate grid test, strict rank and tail bounds, partial logarithm, integral specialization and uniformity. |
| [Finding](#finding) | [C1475 argument](../../claims/Yin_C_A1475_v1.md#argument) | Whole proof from the formal two-rank table through finite extraction, realization at one scale and the partial integral. |
| [Finding](#finding) | [C1474 v1](../../claims/Yin_C_A1474_v1.md#statement) | Section inequalities (2)–(3) with normal kernel and the finite estimates behind the scaled rank. |
| [Finding](#finding) | [C1474 argument](../../claims/Yin_C_A1474_v1.md#argument) | Row and column comparisons, affiliated cutoff, finite product errors and triangular lower bound used in C1475. |
| [Finding](#finding) | [C1439 v1](../../claims/Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Tuple signs, kernel regularity and finite length from a faithful grid rank. |
| [Finding](#finding) | [C1436 v1](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Block orbits, matrix units and homogeneous units in the stabilizer corner. |
| [Finding](#finding) | [C1438 v1](../../claims/Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Ordinary compression (2), corner lift comparison and both box limits from (3). |
| [Finding](#finding) | [C814 v1](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Cyclic formula (3), comparison on all rectangular matrices and integrality on each corner. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coordinate graph equations and (8) for the full range projection. |
| [Finding](#finding) | [C1440 v1](../../claims/Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Computable positive logarithm bounds by arithmetic, and the separate full loss comparison. |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both graph matrices in (1) for the kernel expressions before specialization. |
| [Finding](#finding) | [C1473 v1](../../claims/Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) | Spectral tail convention and partial negative logarithm including split atoms. |
