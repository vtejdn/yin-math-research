---
author: Yin
---

# A norm bound forcing a graph with finitely many vertex orbits to stay near a line

Three long arms at a branch have limiting norm \(3/\sqrt2\).
A second branch along one of them gives a strict improvement even with arbitrary phases on the edges.
Finite orbit count supplies the second branch close enough to absorb the loss from truncating the three arms.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
For the limiting number in the finite unweighted problem see [Kumar, Mohar, Pragada and Zhan, Theorem 3](../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) and their [Lemma 15](../literature/pdf/KMPZ25--arxiv-v1.pdf#page=10).
All estimates below are direct.

## Statement

Let \(X\) be an infinite connected simple bipartite graph with an action by graph automorphisms having at most \(d\) vertex orbits, \(1\le d<\infty\) an integer.
Let \(S\) be a bounded Hermitian weighted adjacency operator on \(\ell^2(X)\), with zero diagonal and weights of modulus at least one on every edge.
The action need only preserve the unweighted graph.
Put
\[
 \lambda=3/\sqrt2,\qquad
 R=2d+16,\qquad L=14R+10,\qquad
 W=2dL+10R,\qquad J=(W+1)(2\cdot3^R-1).
\]
Assume
\[
                 \|S\|^2\le\lambda^2+2^{-2d-14}.                  \tag{1}
\]
Then there is a two-sided geodesic and every vertex has distance at most \(R\) to **each** such geodesic.

For any such geodesic \(P=(P_i)_{i\in\mathbb Z}\), choose a nearest index \(\pi(v)\) at each vertex \(v\).
There is an element \(g\) of the acting group with
\[
           L-10R\le\pi(gv)-\pi(v)\le W \qquad(v\in X).              \tag{2}
\]
In particular \(\langle g\rangle\) is infinite cyclic with at most \(J\) vertex orbits, each meeting \(0\le\pi\le W\).
For a free action this subgroup has index at most \(J\).

## Argument

### Obtaining three arms

Testing \(S\) on a vertex gives degree at most four.
An infinite connected graph of bounded degree contains geodesic segments of arbitrarily large length.
Move their midpoints into a finite set of orbit representatives.
A subsequence agrees on each fixed central segment by local finiteness and diagonal extraction, giving a two-sided geodesic.

Fix one such line and suppose there is a vertex of distance at least \(R+1\) from it.
Take an initial segment \(x_0,\dots,x_{R+1}\) of a shortest path from the line to this vertex.
Each \(x_j\) has distance \(j\) to the line.
The neighbors of \(x_1\) on the line are pairwise at distance at most two and at even distances by bipartiteness.
There are at most two.

If there is just one neighbor, put it at index zero and take \(Q_j=x_j\) for \(1\le j\le R\).
If there are two, replace the intervening vertex on the line by \(x_1\) and put \(x_1\) at index zero.
This is still a geodesic, since a shortcut would shorten the path between unchanged vertices on opposite sides of the altered segment.
In this case put \(Q_j=x_{j+1}\) for \(1\le j\le R\).
Its distance to the new line is exactly \(j\) since all unchanged points have distance at least \(j+1\) from \(x_{j+1}\).
In either case call the resulting line \(P\).
The branch \(Q_1,\dots,Q_R\) is induced, has \(\operatorname{dist}(Q_j,P)=j\) and its only edge to the line is \(Q_1P_0\).
Thus the three arms truncated at length \(R\) induce a tree.

### An extra coordinate of the image

Set \(s=2^{-1/2}\).
Take a vector \(u\) supported on this tree with value one at the center and modulus \(s^j\) at depth \(j\) on each arm.
Choose phases recursively so conjugating by these phases makes every tree edge positive.
Since \(\lambda=3s=s+s^{-1}\), the image has modulus at least \(\lambda |u|\) at the center and all interior vertices.
At each tip it has modulus at least \(\lambda s^R-s^{R+1}=s^{R-1}\).
Thus
\[
             \|(Su)_{\rm tree}\|^2
              \ge\lambda^2\|u\|^2-9\cdot 2^{-R},
             \qquad \|u\|^2=1+3\sum_{j=1}^R2^{-j}<4 .              \tag{3}
\]
Indeed the loss per tip is at most \(2\lambda s^{2R+1}=3\cdot2^{-R}\).

The orbit graph is connected.
Within distance \(d\) of \(P_{d+6}\) there is a vertex of the orbit of \(P_0\), hence of degree at least three.
To see this, lift a simple path of orbits one edge at a time, moving the initial vertex of each chosen edge to the current vertex by an automorphism.
Either the lift leaves the line or it ends on the line at a vertex with a neighbor off the line.
In both cases some \(P_i\), \(6\le i\le2d+6\), has a neighbor \(z\) off the line.

This \(z\) lies outside the tree and meets no \(Q_j\).
Indeed adjacency to \(Q_j\) would give \(j\le2\) by the distance to the line and then \(i\le j+2\) via the center.
It meets at most two points of \(P\).
If there are two, their indices differ by two, both are positive and both are less than \(R\).
At either contact the two line edges already contribute at least two to the squared norm of the column.
By (1) the weight from the line to \(z\) has modulus below \(8/5\).
For contacts \(k,k+2\) the reverse triangle inequality now gives
\[
               |(Su)_z|\ge s^k-(8/5)s^{k+2}=s^k/5\ge s^i/5 .
\]
The bound also holds with one contact.
Together with (3) this implies
\[
   \|S\|^2-\lambda^2\ge
    \frac{2^{-2d-6}/25-9\cdot2^{-2d-16}}{4}>2^{-2d-14},
\]
a contradiction.
This proves the distance assertion for the originally chosen line.

### Finding a translation

Return to any two-sided geodesic \(P\).
Projection to its indices gives
\[
 \big|d_X(v,w)-|\pi(v)-\pi(w)|\big|\le 2R .                         \tag{4}
\]
For an automorphism \(h\) in the action, the indices \(\pi(hP_j)\) escape every bounded interval as \(j\) tends to positive infinity by (4).
Their jumps have size at most \(1+2R\), so they tend to one end \(\sigma_h\in\{1,-1\}\).
Compare the distances from \(hP_j\) to \(hP_0\) and to \(hv\) for large \(j\).
The difference differs from \(\sigma_h(\pi(hv)-\pi(hP_0))\) by at most \(4R\).
Before applying \(h\), the same difference \(j-d_X(P_j,v)\) differs from \(\pi(v)\) by at most \(R\).
Hence
\[
         |\pi(hv)-\pi(hP_0)-\sigma_h\pi(v)|\le 5R.                  \tag{5}
\]
Applying (5) twice to points escaping to infinity shows \(\sigma_{hk}=\sigma_h\sigma_k\).

The subgroup with positive sign has index at most two and at most \(2d\) orbits.
Among \(P_{aL}\) for \(0\le a\le2d\), two belong to one of these orbits.
Take \(g\) of positive sign sending the earlier to the later, a displacement between \(L\) and \(2dL\).
Apply (5) at the earlier point and at \(v\) and subtract to get (2).

The increase in (2) is strictly positive.
Every orbit under powers of \(g\) therefore crosses from negative to nonnegative index with a jump of size at most \(W\).
The resulting band has at most \(J\) vertices by the bound \(1+4\sum_{j=0}^{R-1}3^j=2\cdot3^R-1\) on each ball of radius \(R\).
If the action is free, the number of cyclic subgroup orbits inside any one orbit of the acting group equals the subgroup index.

## Current assessment

[Selected decision](#decision-reviewed-branching-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:09 |
| status | open |
| reason | The strict norm estimate and quantitative action statement await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit squared norm bound forcing proximity to every geodesic line and a cyclic subgroup with bounded orbit count. |
| argument | [Argument](#argument) | Induced tripod, a second branch, the uncancelled image coordinate, and a translation from the two ends. |
| support | [KMPZ25](../literature/pdf/KMPZ25--arxiv-v1.pdf#page=10) | Lemma 15 gives the classical finite unweighted star limit for comparison. |

### Decision reviewed-branching-bound

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:12 |
| status | proved |
| reason | I accept the proof. R1721 checks the second branch, the uniform bound against phase cancellation and the projection argument for a finite-index translation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit squared norm bound forcing proximity to every geodesic line and a cyclic subgroup with bounded orbit count. |
| argument | [Argument](#argument) | Induced tripod, a second branch, the uncancelled image coordinate, and a translation from the two ends. |
| support | [KMPZ25](../literature/pdf/KMPZ25--arxiv-v1.pdf#page=10) | Lemma 15 gives the classical finite unweighted star limit for comparison. |
| review | [R1721](../audits/reviews/Yin_R_A1721_v1.md#finding) | Independent inspection of the full graph and action statement, constants and finite star comparison. |
