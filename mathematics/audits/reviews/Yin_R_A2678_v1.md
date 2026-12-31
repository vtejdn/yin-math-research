---
author: Yin
---

# Independent review of the product test and graph wreath products in C2694 v1

## Finding

At 2026-12-31T07:16 UTC I found the full statement of C2694 v1 supported by its argument with the indicated fixed inputs.
I reviewed it as a separate agent uninvolved in the proof development.
I read the statement, argument and A0006 v2 contract, then the relevant mathematics of C2535, C2585, C2586 and C2588.
I received no earlier findings, development discussion or author defense.

### The finite tests

Essential freeness gives necessity for every generating list.
One generating list per group suffices for the converse since the finitely many translations and addresses used for finitely many moments have word representatives.
For paths \(u,v\) in one block, equality of endpoints is the fixed point test for \(v^{-1}u\), using actual inverses even in the absence of a group action.
For \(N\) comparisons with errors below \(\delta\) each, the exceptional measure is at most \(N\delta\).
Full group maps preserve measure, so the finitely many endpoints lie almost surely in the standard Borel part where the separating codes work.
The codes can be chosen after the model, including on atomic spaces.

For \(f u_g\) the step from \(z\) to \(gz\) reads \(f(gz)\), and the reverse step reads the same real coefficient at its start.
At position \(h\) the bit at \(q\) belongs to \(x_{h^{-1}q}\), hence to the path endpoint \(q^{-1}h\) in inverse indexing.
On the joint good set the name and bit index in each block therefore identify exactly the repeated reads in that block.
Independent tables across blocks reproduce the Bernoulli joint law even for paths coinciding in only some blocks.
Return requires equality in all blocks.
The good set is independent of the tables, and each fixed table gives measurable integer coefficients multiplying permutation kernels in the stipulated product relation.
Consequently one may average the Gram laws with MDC already available for each table.

The finite expansion bounds the moment errors by constants times the exceptional measure.
The number of translations and coefficient bounds control the model norms uniformly for each fixed test matrix.
The trace mass is the number of columns.
Convergence of all moments on the common compact interval gives weak convergence.
For the logarithm assigned zero at zero, upper semicontinuity gives the limiting integral at least the upper limit of the integrals.
This follows by first truncating the function below at \(-M\) and then letting \(M\) increase to infinity.
Halving gives the omitted-zero singular integral.
The cylinder approximation works at fixed translation support, followed by removal of the translation cutoff using the original row and column bounds.
Both steps give trace square convergence and hence Gram moment convergence, without a kernel dimension assumption.

### The action and the iterations

For total shift \(p\) and shift prefix \(a\), the suffix acting before the lamp has shift \(a^{-1}p\).
Applying (3) there compares its color with that of \(av\) at \(px\).
All these points have the original law, so a finite union bound also covers the induced graph test at \(px\).
Orbit refinement respects the group identifications.
Retractions on both sides reduce the identity decision to isomorphic induced products.
The lamp maps preserve probability piecewise and fix the coordinate defining the pieces.
For \(p=1\) the independent lamp shift tests the resulting element by essential freeness, while \(p\ne1\) already precludes return almost surely.
With no lamps the position factor suffices.
C2586 part 1 applies simultaneously to all color blocks and singleton position and unchanged entries, using repetitions before grouping.

In C2585 the overlap of the two translated Følner sets divided by their union size tends to one for the finite tests.
With a common label field for each orbit, the minimum on each such union lies in the intersection with precisely that probability, giving the requisite paired lifts.
The possible lifts form a finite test upstairs, where each oriented edge orbit contributes at most one outgoing neighbor per site.
Independent names separate the finite lists with arbitrarily high probability.
Splitting the regular labels supplies all these fields on \(B_P\), with no lamp hypothesis needed for the coloring.

C2586 parts 1 and 2 give the other finite graph, sofic, subgroup and union operations, including the all-sofic case.
Finite induced products exhaust countable graph products.
Marked limits preserve any finite set of word decisions eventually.
For an embedding into an arbitrary product, one coordinate per tested nonidentity suffices on each finitely generated subgroup, allowing the trivial image for an empty set of nonidentities.
These tests work simultaneously in finite lists, which also justifies unions at limit stages.

The regular complete graph gives the restricted direct sum.
C2588 supplies the product hypothesis with repetitions and the nonhalting group \(P_i\) used as \(H\).
At each wreath operation the positions and one lamp generate, so finite generation and triviality of all maps to sofic groups pass to every bracketing.
Torsion projects trivially and the direct sum is torsion-free.
Constant coefficients give the regular trace by C2535, hence the uniform bound zero for both questions on the stated class.
The direct references suffice for these uses.
This review takes the earlier results as inputs and does not audit their full ancestry, external sources or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2694 statement](../../claims/Yin_C_A2694_v1.md#statement) | All quantifiers, product equivalence, class operations and examples. |
| [Finding](#finding) | [C2694 argument](../../claims/Yin_C_A2694_v1.md#argument) | Whole proof, including measurable models, trace limits, graph actions and iteration. |
| [Finding](#finding) | [C2535 definition](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Relation, shift, matrix and trace conventions. |
| [Finding](#finding) | [C2535 moments](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Kernel truncation and constant coefficients. |
| [Finding](#finding) | [C2585 labels](../../claims/Yin_C_A2585_v1.md#integer-coefficients-depending-on-labels) | Inverse indexing of label reads. |
| [Finding](#finding) | [C2585 lists](../../claims/Yin_C_A2585_v1.md#finite-outgoing-lists) | Induced graph test on the lifted sites. |
| [Finding](#finding) | [C2585 lifts](../../claims/Yin_C_A2585_v1.md#amenable-vertex-stabilizers) | Measurable coloring from the regular shift. |
| [Finding](#finding) | [C2586 statement](../../claims/Yin_C_A2586_v1.md#statement) | Product hypothesis and applications of parts 1 and 2. |
| [Finding](#finding) | [C2586 label fields](../../claims/Yin_C_A2586_v1.md#supplying-one-regular-label-field-per-block) | Finite cylinder reduction and blockwise labels. |
| [Finding](#finding) | [C2588 statement](../../claims/Yin_C_A2588_v1.md#statement) | Repeated lists and the properties of the nonhalting group. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and restricted scope of the two bounds. |
