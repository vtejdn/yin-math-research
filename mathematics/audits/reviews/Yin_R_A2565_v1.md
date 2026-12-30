---
author: Yin
---
# Independent review of the transfer from separate Bernoulli shifts to graph products

## Finding

At 2026-12-30T18:12 UTC an isolated agent working for Yin reviewed the complete [statement](../../claims/Yin_C_A2586_v1.md#statement) and [argument](../../claims/Yin_C_A2586_v1.md#argument) of C2586 v1.
The reviewer had no role in developing the proof and received the fixed mathematics, the relevant contract, the direct inputs and the source passages without development discussion or prior findings.
I find all three assertions and the stated determinant consequences valid.
The hypothesis concerns the specified product action, including the independent factor \(W\) when present.
The list in (1) is finite throughout, including when sofic entries are added.

### The vertex actions and their joint tests

The action of the direct product is essentially free since a nonidentity component moves its own Bernoulli configuration almost surely.
The same applies to the target action, even with an arbitrary probability preserving action on the additional factor.
In the orbit convention of [C2535](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments), the diagonal permutation field at \(h\) reads the original label at \(h_i^{-1}\).
Conjugating left translation by this field gives (2) exactly.
Conjugation preserves all vertex relations, and for neighboring vertices both the tuple supports and the label fields are disjoint.
The homomorphism to the direct product therefore gives the exact displacement on \(W\) at every prefix.

For separation I checked the [word reduction in C2585](../../claims/Yin_C_A2585_v1.md#finite-permutation-tests-in-a-graph-product) and the extra issue of revisiting a group position.
Write \(x,y\) for the incoming and outgoing subtuples of a step and \(u\) for its intermediate argument.
The two revealed pairs are \((u,x)\) at the source and \((u,y)\) at the destination.
Thus the previous inputs and outputs of the vertex steps are precisely the exposed **values** of these permutations.
Freshness of the private coordinate leaves only the preceding output as a possible match for a new input.
An intervening nonneighbor changes a shared coordinate, excluding that match even after further changes.
No distinctness from the old intermediate arguments is needed.

Given the exposed pairs, the residual bijections have independent uniform completions because the choices so far are determined by those pairs.
The source and destination have different indices since \(a\ne e\).
For \(M=m^d>2l\) the conditional chance of failure at this step is at most
\[
             \frac{2l}{M-2l}+\frac{d(l+1)M}{m(M-2l)} .
\]
The first term covers a previously exposed destination argument and the second counts forbidden coordinates among the remaining destination values.
Since \(d\ge1\), the sum over a fixed reduced word tends to zero uniformly in the initial tuple.
The last changed private coordinate certifies motion.
Testing inverse products and taking a finite union of exceptions gives simultaneous endpoint comparisons in each block, even for paths whose projections agree in only some blocks.

### Diagonal coefficients and the determinant

At \(g\) the label at address \(q\) is the original entry at \(g^{-1}q\), hence the inverse-indexed label at \(q^{-1}g\) as in [C2585](../../claims/Yin_C_A2585_v1.md#integer-coefficients-depending-on-labels).
Conjugating a diagonal lookup by the address path with its adjoint on the left reads the endpoint and restores the current position.
For \(N_i\) tested positions in vertex \(i\), the chance of any collision of different positions under the names is at most \(\sum_i\binom{N_i}{2}/r\).
The \(N_i\) are independent of the tuple sizes.
On the good event, the table indices in a block agree exactly at equal target sites in that block.
Independent tables per block therefore give the correct joint law, including repeated reads and repeated groups.
Conditioning on the comparisons leaves both the tables and \(W\) independent with their original laws.

Each fixed table gives an integral matrix over the given action ring, so its Gram polynomial majorants have nonnegative trace before averaging.
Dividing the model trace by \(\prod_b |S_b|\) leaves the sum on the original matrix diagonal unnormalized.
Every term in each fixed expansion is bounded by the product of its coefficient bounds, and the sum of the translation term bounds controls the operator norm independently of the models.
This proves convergence for each polynomial separately.
The finite translation and cylinder reductions in [C2535](../../claims/Yin_C_A2535_v1.md#the-enumerable-tests) apply also to rectangles with measurable \(W\)-sections by bounded trace-square approximation.
The decreasing majorants on the common bounded Gram spectrum give the omitted-zero logarithm by monotone convergence applied to their differences from the first majorant.
Its trace is twice the singular-value logarithm, including in the extended sense.
This argument requires no continuity of kernel mass.

### Closure and the common choice of groups

For one additional sofic entry the finite inverse-product tests control all address coincidences and returns on the new finite index set.
The model permutations commute with the old translations, so the same averaging argument works with the original labels unchanged.
The empty list starts with the nonzero integer characteristic coefficient of the scalar Gram matrix, also valid at rank zero.
Restriction splits each field into regular shifts on right cosets, whose independent uniform bases combine by interlacing bits.
Essential freeness preserves the finite translation trace, and a finite cylinder test in a directed union is already a test in one member per entry.
Finite induced graph products embed by retraction and exhaust a countable graph product.
This proves both directions for one exceptional vertex, using restriction to that vertex for necessity.

In the [selection in C590](../../claims/Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations) the tentative word algorithms are available for every program code before the diagonal choice, including for all finite product and cyclic wreath expressions.
For any finite list of these expressions, word tests determine return in every component and identify the bits within each entry separately.
Thus a negative rational polynomial trace gives a uniform semidecision, and every failure gives such a witness by the preceding reductions.
Dovetailing over lists allows repetitions and leaves all [earlier tests in C2535](../../claims/Yin_C_A2535_v1.md#simultaneous-choice-of-the-family) in force.
If the enlarged event held at the selected code, C590 (5) would force every encoded machine there to halt.
Its positive case excludes the old failures and makes all tentative expressions sofic, so the finite-list result just checked excludes the additional failure as well.
This contradiction preserves the original halting equivalence and the other conclusions for the newly selected family.

At a successor stage one may simultaneously replace union entries by individual members, subgroup entries by ambient groups and graph entries by finite induced parts.
The concatenated vertex list, using singletons for the other entries, lies in the preceding stage.
Part 1 followed by restriction and directed unions gives the desired joint assertion.
Finitely many entries at a limit stage already occur together earlier.
This justifies the full closure, including graphs with any countable number of the selected nonsofic vertices.
Constant coefficients have the regular trace law, giving zero as a uniform lower bound for these groups in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
The general contract remains outside this finding.

### Source scope

I found the attribution adequate for the steps used here.
[CDH+25b, pp. 1233–1235](../../literature/pdf/CDH%2B25b--published.pdf#page=3) and [p. 1260](../../literature/pdf/CDH%2B25b--published.pdf#page=30) give the overlapping tensor coordinates and permutation conjugations for the sofic model.
[CHR14, Theorem 1.1](../../literature/pdf/CHR14--published.pdf#page=2) gives the sofic graph product theorem.
The [comparisons in C2585](../../claims/Yin_C_A2585_v1.md#comparison-with-soficity-results), including GKP25 v3 p. 2 and GKP26 v1 Definition 1.1 and Theorems 2.20 and 2.35, concern sofic approximations.
The [product hypothesis in C2359 (3)](../../claims/Yin_C_A2359_v1.md#statement) concerns ordinary group determinants.
None supplies a measured determinant assertion for the product action.
I checked the cited constructions and statements at these uses, accepting the underlying results of C590 and C2535 at the indicated interfaces.
This review does not re-audit their earlier dependencies, the external proofs or historical discovery searches.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2586_v1.md#statement) | All three assertions, the extra action, finite lists with repetitions, countable closure and the determinant consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2586_v1.md#argument) | Whole proof, including conditional exposures, blockwise label laws, trace limits, sofic extension, simultaneous selection and the cited interfaces. |
