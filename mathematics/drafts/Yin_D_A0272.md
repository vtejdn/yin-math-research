---
author: Yin
---

# Measured approximations with arbitrary lamps and positions

For A0006 v2 on S42, the measured coefficients of D271 suggest keeping the point transformations themselves.
C2585 uses finite models for the lamp groups when applying its graph coloring test.
C2586 supplies a simultaneous determinant condition on finite products of actions.
We ask whether it persists when the graph and its position action are used together, even with no sofic input left.

## An approximation test for the product of actions

Fix a finite list \(G_i\) of countable groups and use the condition of C2586 on their separate regular Bernoulli shifts.
Suppose for each finite list of word identity tests and each positive tolerance there are probability preserving orbit relations \(R_i\) on standard spaces \(X_i\).
Require the measured determinant condition on the **product** of the relations.
For each \(G_i\) approximate the required translations by invertible measure preserving transformations with graphs in \(R_i\).
Use inverses for reverse moves.
For each tested word, the measure of the set of fixed points differs from the identity indicator in \(G_i\) by less than the tolerance.
The spaces and models may change with the test.
Finite matrix amplifications can be included as products with finite full relations.

This suffices for the product condition of C2586.
Fix finite translation matrices and finite Bernoulli readings in each block, and apply the rational polynomial moment majorants of C2535.
All tested paths, their prefixes and address words reach a finite list of points in each \(X_i\).
Require all pairwise endpoint comparisons by using inverse products.
Outside a small event the equality patterns are correct, including comparisons across full paths with the same projection to a block.
Assign finite names by the first bits of a separating code on \(X_i\).
The probability of different tested points with equal names decreases to zero as the length increases, by bounded convergence.
Use an external random table of independent Bernoulli bits on these names in each block.
For each fixed table the corresponding functions are measurable bounded integer coefficients.
The translation and lookup operators are integral elements in the relation, with bounded row and column supports.
Averaging over the tables supplies the joint distribution of the required labels on the good event.
Since the source has the sign for every table, the fixed bounded moment tests pass on the target.
The converse uses the actual Bernoulli shifts.
This replaces a regular group-ring model or a fresh independent field on the model space by arbitrary pmp transformations of the tested relations.

## Graphs with an action

Start from countable groups for which every finite list with repetitions satisfies the condition.
Take a graph action \(P\curvearrowright E\) as in C2585, admitting its tests (1) on the Bernoulli shift of \(P\).
For instance every vertex stabilizer may be amenable.
Use arbitrary groups from the class for the lamps, with the same choice along each orbit.
Use the finite coloring test of C2585 and take the graph product \(K\) of the actual lamp groups on the finite colored graph, without replacing them by permutations of a finite set.
By C2586 the action of \(K\times P\) on \(B_K\times B_P\) is available as a model relation.
A shift mark acts only on \(B_P\), and a lamp mark chooses its copy at the current color according to \(B_P\), then acts by that translation on \(B_K\).
The inverse is exact.
The argument of C2585 (2) reads the word in the correct colored positions at its endpoint in \(P\), away from a small exceptional event.
For a nonidentity lamp product the true Bernoulli shift moves almost every point conditionally on the coloring.
Thus the first test applies simultaneously on every finite list of these semidirect products, using the product condition for the entire input list before grouping.
This should include arbitrary restricted wreath products of the resulting groups on nonamenable positions and with nonsofic lamps, with the full determinant sign.
