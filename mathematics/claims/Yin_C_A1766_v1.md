---
author: Yin
---

# Long chains whose removal leaves only finite components of a cover

Suppose an infinite bipartite graph has a free cocompact action by a group that is not virtually cyclic.
If the squared norm exceeds \(9/2\) by at most \(2^{-t}\), some chain in the quotient has almost \(t\) internal vertices of degree two.
Even after cutting this chain, any surviving infinite component forces another long chain.
The length estimate loses at most a fixed additive constant per cut.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
They use [the extra coordinate in C1761](Yin_C_A1761_v1.md#an-extra-coordinate-of-the-image) in an intrinsic geodesic of a component after deletion.

## Statement

Let \(X\) be an infinite connected simple bipartite graph, with a group \(H\) acting freely on its vertices by automorphisms preserving the two sides.
Suppose the quotient multigraph \(F\) is finite and \(H\) is not virtually cyclic.
Let \(S\) be a bounded Hermitian adjacency operator with zero diagonal and weights of modulus at least one on all edges.
The weights need not descend to the quotient.
Let \(k,t\) be positive integers satisfying
\[
                    t\ge20k+10,\qquad
                    \|S\|^2\le9/2+2^{-t}.                          \tag{1}
\]

A chain of \(F\) runs from one vertex of degree different from two to another, possibly the same, through vertices of degree two, continuing without backtracking.
Count parallel edges separately.
For a cut delete the interior of a chain in \(F\) and all its lifts in \(X\), retaining both ends.
Use chains of the original \(F\) throughout.

Starting with \(X\), one can make cuts, stopping when every remaining component of \(X\) is finite or after \(k\) cuts.
At step \(j\le k\), as long as there is an infinite component, one can cut a previously uncut chain with at least \(t-20j\) distinct interior vertices in \(F\).
In particular, if
\[
                      |V(F)|<kt-10k(k+1),                           \tag{2}
\]
fewer than \(k\) cuts suffice to leave only finite components.
For the same conclusion one can instead remove just one interior edge of each selected chain together with all its lifts.

## Argument

### Quotients and intrinsic lines

Every vertex has degree at most four by (1).
The projection onto \(F\) gives a bijection on incident edges because the action preserves the two sides and no nonidentity element fixes a vertex.
In particular simple paths project to walks without immediate reversal.
After any cuts each connected component \(Y\) of the remainder has finitely many orbits under its stabilizer.
Indeed vertices there with the same type are still related by an automorphism taking that component to itself.
Consequently if \(Y\) is infinite it has a two-sided geodesic for its own path distance, by moving midpoints of long minimizing segments and taking a diagonal subsequence as in [C1761](Yin_C_A1761_v1.md#obtaining-three-arms).

For \(Y=X\), distances to any such line are unbounded.
Otherwise the [translation argument of C1761](Yin_C_A1761_v1.md#finding-a-translation) with any positive integer radius bounding those distances gives a cyclic subgroup of finite index.
That argument uses only the distance bound, finite orbit count, bounded degree and freeness.
In particular \(F\) cannot consist solely of vertices of degree two, as then \(X\) would be a line.
The chains in \(F\) now have disjoint interiors without repetitions.
Indeed a component of the subgraph induced by degree-two vertices is a path, possibly a single vertex, since a cycle there would occupy the whole connected graph.

### Finding the third arm after earlier cuts

At step \(j\) suppose the previous cuts meet the bounds and \(Y\) is an infinite remaining component.
Set
\[
                   h=t-20(j-1)-4\ge26 .
\]
Choose an intrinsic geodesic line in \(Y\).
If \(Y=X\), use a path from the line to a vertex at distance at least \(h+1\), minimizing from the line.
If there have been earlier cuts, some vertex of \(Y\) is incident in \(X\) to a deleted chain, by connectedness of \(X\).
Take a shortest path from the line to such a vertex \(w\) in \(Y\), allowing length zero.
Continue from \(w\) into an incident deleted chain until the combined path has length at least \(h+1\).
Every earlier cut had at least \(t-20(j-1)=h+4\) interior vertices, so this continuation can stay at least three edges short of the far end, even on a chain returning to the same vertex.
In both cases keep the first \(h+1\) edges, writing \(x_0,\dots,x_{h+1}\) for the vertices.

While the path stays in \(Y\), \(x_b\) has intrinsic distance \(b\) from the line.
The continuation within a deleted chain uses only vertices of degree two in \(X\) and has no further contact with \(Y\).
If \(x_1\) meets two line vertices, it belongs to \(Y\) and these contacts are two apart by bipartiteness and intrinsic geodesicity.
Replace the intervening vertex by \(x_1\), retaining intrinsic geodesicity, and start the branch from \(x_1\).
Otherwise start it from \(x_0\).
These are the only cases by the distance bound between contacts, also when the first step goes into a deleted chain.

Call the resulting line \(P\), centered at the branch origin, and the next \(h\) vertices on the branch \(Q_1,\dots,Q_h\).
As in [the three-arm construction](Yin_C_A1761_v1.md#obtaining-three-arms), every \(Q_b\) in \(Y\) has intrinsic distance \(b\) from \(P\), with just the first vertex adjacent to the line and then only to the origin.
This assertion about line adjacency applies to the whole branch also when \(Q_1\) is outside \(Y\).
The part inside \(Y\) is induced since \(Y\) is an induced subgraph of \(X\) and the original path was minimizing there.
The continuation has no chords by its two incident edges at each vertex and the unused length at the far end.
Thus the three arms of length \(h\) induce a tree in \(X\).

### A long stretch with no further edges

Take \(6\le i\le h-10\).
Suppose \(P_i\) has in \(X\) a neighbor \(z\) other than its two line neighbors.
It is outside the tree.
If \(z\in Y\), then it meets at most two points of \(P\), two apart in the case of two contacts.
Meeting some \(Q_b\in Y\) would give \(b\le2\) by intrinsic distance and then \(i\le4\) via the branch origin.
It cannot meet the part of the branch outside \(Y\), since that part only meets \(Y\) at its initial endpoint, which is on the tree.
If \(z\notin Y\), it is the first internal vertex of a deleted chain at \(P_i\).
It meets just one line point and cannot meet any \(Q_b\).
Indeed the only other neighbor is farther along that chain, and the branch would have to enter it from the opposite end and traverse all but at most one of its interior vertices, more than \(h\) steps.

Use the unit central value and moduli \(s^b\) at depth \(b\), \(s=2^{-1/2}\), on the induced tree, with phases adjusted along its edges and zero elsewhere.
By [C1761 (3) and its extra coordinate estimate](Yin_C_A1761_v1.md#an-extra-coordinate-of-the-image) the squared norm inside the tree loses at most \(9\cdot2^{-h}\) from \(9/2\) times the squared input norm.
At \(z\) the modulus is at least \(s^i/5\), since two line contacts differ by a factor of two in vector modulus and the weights there have modulus less than \(8/5\) by (1) and the two line edges.
Both possible contacts are within the tree.
The squared input norm is below four.
Consequently
\[
           \|S\|^2-\frac92
                 \ge\frac{2^{10}/25-9}{4}\,2^{-h}>2^{-t},
\]
a contradiction.

Thus \(P_6,\dots,P_{h-10}\) all have degree exactly two in the original graph.
Their projections are consecutive interior vertices of an uncut original chain.
They are distinct since the degree-two part of \(F\) is a union of paths and the projection never reverses immediately.
This gives \(h-15=t-20j+1\) vertices and proves the inductive step.

Disjointness gives at least \(\sum_{j=1}^k(t-20j)\) quotient vertices if \(k\) cuts occur, proving (2).
Removing just one interior edge of every selected chain instead attaches finite paths to the retained vertices.
There are only finitely many attachments to any finite component, proving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-long-chains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:25 |
| status | open |
| reason | The estimates after successive cuts and the induced tree argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Successive long chains with disjoint interiors and a bound on cuts leaving finite components of the cover. |
| argument | [Argument](#argument) | Geodesics in remaining components, a third arm along a deleted chain and an extra coordinate in the original graph. |
| dependency | [C1761](Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Existence of lines, the translation argument at any finite width, tree modification and the norm calculation. |

### Decision reviewed-long-chains

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:28 |
| status | proved |
| reason | I accept the proof. R1726 verifies the intrinsic distances, exclusion of a second contact through a deleted chain and the disjoint interior count. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Successive long chains with disjoint interiors and a bound on cuts leaving finite components of the cover. |
| argument | [Argument](#argument) | Geodesics in remaining components, a third arm along a deleted chain and an extra coordinate in the original graph. |
| dependency | [C1761](Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Existence of lines, the translation argument at any finite width, tree modification and the norm calculation. |
| review | [R1726](../audits/reviews/Yin_R_A1726_v1.md#finding) | Independent inspection of the full iteration, constants and replacement by single-edge cuts. |
