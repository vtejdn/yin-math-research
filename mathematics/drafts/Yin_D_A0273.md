---
author: Yin
---

# Comparing the product of Bernoulli actions across amenable edges

For A0006 v2 on S42, C2536 passes the measured sign through graphs of groups with amenable edges on one action.
For the product hypothesis of C2586, taking a product of the whole graph with an external group would make the edge groups nonamenable in general.
D272 suggests instead using permutations in the full group of a measured equivalence relation, leaving other test blocks untouched.
The normal form and action conventions are those of C377 v4 and C695.
The edge partitions are related to C2536 and the shared minimum in C2688.

Take one finite list of word tests in the fundamental group.
Choose based loop representatives and finite reductions of the tested words to reduced loops.
For each required vertex \(J_v\) use the regular Bernoulli action if infinite, and the finite regular action if finite.
The product of these spaces in the block has an ergodic relation \(R\).
For a finite product of such blocks the entire product relation has MDC by the original product assumption and finite amplifications.
Infinite Bernoulli shifts are ergodic since cylinder sets with disjoint addresses are independent and one may translate two fixed finite lists apart.
A finite full relation just supplies a matrix factor.

For each unoriented edge, work on the same base space at both ends.
If \(A\) is finite use exact \(A\)-orbits and choose measurable centers.
If infinite, use a left Følner set \(F\) and choose at \(x\) the center of least independent label among \(a^{-1}x,\ a\in F\).
The \(A\)-actions at the two ends are free and the vertex Bernoulli labels along each are independent.
Thus the two lists of measurable center sets for the various nonempty shapes \(I\subset F\) have exactly the same measures.
Opposite incidences at a loop can be treated on this same space.
Within \(R\), pair the two center sets of each shape by a measurable partial bijection.
For two equal-measure sets this follows by pairing greedily via the countably many transformations of an ergodic generating group.
Translate the matched centers by the common member of \(I\) to define the whole edge permutation.
It conjugates the finitely many tested edge labels up to a small probability of leaving the chosen part.

To keep the nontrivial reduced paths, assign a finite code of the source center to each paired part and a separate alphabet to each unoriented edge.
Adjoin a finite common index, on which the edge permutation acts by the letter corresponding to its code, with the reverse edge using the inverse of that very letter.
This still respects the approximate edge transports on the retained pieces.
In a reduced path the only possible first cancellation is between adjacent opposite edges.
Their intervening vertex element is outside the edge image, so it leaves the whole orbit of that incidence and the next part must be different.
The two codes therefore differ with arbitrarily high probability if the coding is sufficiently fine, since the base paths are fixed before coding.
Use a finite quotient of the free group separating every nonempty reduced word through the maximal crossing count, acting regularly.
It is enough to complete the partial permutations on each path to permutations of a finite set and use the finite group they generate.
Thus all positive length reduced paths move the index with high probability.
Without crossings, essential freeness treats a nontrivial vertex element.
The finite word test then passes while keeping the product of all the model relations inside the original hypothesis up to finite amplification.
This gives simultaneous closure under graph actions with finite color tests, graph products, and graphs of groups over amenable edges, allowing these operations in alternating order.
