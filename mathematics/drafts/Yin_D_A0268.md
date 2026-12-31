---
author: Yin
---

# Rank comparison through edge counts in a quotient

For A0006 v2 on S49, D266's test at length \(2^j/\sqrt j\) requires a discrepancy of order \(1/j\).
C2688 excludes this if a single marking has a sufficiently invariant finite set in a ball.
We test extensions with an abelian kernel, including every metabelian marking.
The flow coordinates are the ones in C2202 and its attribution to SZ15.
For the present argument path independence can be checked directly without any general embedding theorem.

Let \(G\) have a generating \(d\)-tuple and \(G\to Q\) an abelian-kernel quotient with a nonempty finite set \(F\) right invariant up to small error on each mark.
Use positive directed edges of the quotient Cayley graph indexed by the origin and the letter, keeping loops and parallel edges.
Consider pairs consisting of a position in \(Q\) and a finitely supported integer count on all positive edges.
A positive letter moves the position on the right and increases the traversed count by one.
Its inverse undoes the move.
At every starting position a closed path of zero net counts is trivial in \(G\), since a spanning tree supplies path representatives and the remaining kernel terms commute.
A path between two pairs in one orbit thus specifies a well-defined element of \(G\).

Take the uniform distribution at the positions of \(F\) and all independent counts from \([-n,n]\) on edges internal to \(F\), with zero outside.
The cost of one right move in total variation is at most the exit probability plus \(1/(2n+1)\).
Within each orbit and each internal connected component of positions, one can realize every pair of states in the resulting finite list at word distance \(O(d n|F|)\).
Indeed the difference of the counts on the component has the right divergence and can be traversed after appending both orientations of a spanning tree.
If the list includes other components, partition further by equality of the exterior counts, so the two states being compared agree there.
Right moves staying in the list do not cross these parts.
Choose origins separately, obtaining a pushed distribution on \(G\) of radius \(O(d n|F|)\) with the same bound on right translation errors.
One may also select just one part minimizing the sum of exit proportions, and use one finite set.
This last selection must check injectivity of the realization map.
A pushforward of the entire measure avoids that issue and is enough for the weighted form of C2688 after inversion.

For a marked metabelian group take the abelianization for \(Q\).
Push a uniform box in \(\mathbb Z^d\) onto \(Q\) and take a level set of its density with small total relative boundary.
One can arrange \(|F|\le n^d\) and total exit fraction at most \(d/n\).
Thus the rank comparison with **any** marking agreeing through length \(R\) costs \(O_d(R^{-1/(d+1)})\).
The estimate excludes the critical comparison for these groups and for vertex changes in graph products.
There is no reason to require the comparison marking to be solvable.
Test further changes through the quotient when a direct finite support estimate would give only logarithmic accuracy.
