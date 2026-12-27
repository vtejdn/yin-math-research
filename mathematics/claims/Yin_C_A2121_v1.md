---
author: Yin
---

# A fixed immersed graph either embeds or generates the entire matching group

There is a dichotomy for **every** fixed finite list of words in the rose.
Its subgroup in the free group either embeds under the random quotient, with a linear lower bound on lengths, or maps onto the entire group.
The decision at the threshold uses a prescribed interval of letters which the graph misses everywhere.
In addition, at bounded cycle rank the absence of a bounded subgraph on the generating side of the test forces a **uniform** exponential decay estimate.
This latter assertion will allow graphs chosen after sampling.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
The starting points are [the language estimate of C2111](Yin_C_A2111_v1.md#a-uniform-language-estimate) and the [count of cycles under girth conditioning in C2119](Yin_C_A2119_v1.md#counting-the-cycles-with-a-prescribed-word).

## Statement

Take [the original matching law of C2106](Yin_C_A2106_v1.md#the-original-matching-law), with quotient \(\pi:F\to G\), signed letters \(T\), girth threshold \(L=\lfloor c_0\log n\rfloor\) and turn weights \(w(t,u)\).
For a reduced word \(P\) let \(p(P)\) be the product of its turn weights, one for lengths zero and one.
Use unit edges with inverse letters on reversal.
For a finite graph \(X\) immersed in the rose, so outgoing letters at a vertex are distinct, put
\[
           a_h(X)=\sum_{|P|=h} p(P),\qquad
           \lambda(X)=\lim_{h\to\infty}a_h(X)^{1/h}
                      =\inf_{h\ge1}a_h(X)^{1/h}.                   \tag{1}
\]
The sum is over immersed paths with specified start and orientation, counting paths even if their words coincide.
The limit exists since \(a_{h+l}\le a_h a_l\) by cutting a path and dropping one turn.
Indeed fix \(h\) and use division with remainder to bound the upper limit by \(a_h^{1/h}\), with eventual vanishing if \(a_h=0\).

Fix a finite connected \(X\) without leaves, and take \(K\le F\) to be the subgroup of labels of loops at any chosen vertex.

* If \(\lambda(X)<1\), with probability tending to one
  \[
                 |\pi(g)|_T\ge c_X |g|\qquad(g\in K)               \tag{2}
  \]
  with a fixed \(c_X>0\), and \(\pi(K)\) is a proper free subgroup.
* If \(\lambda(X)\ge1\), with probability tending to one
  \[
                              \pi(K)=G.                              \tag{3}
  \]
  For every rose letter \(t\), a based loop of length \(O_X(L)\) has image \(\pi(t)\).

This applies to a fixed finite list by folding and pruning, up to a fixed conjugation.
The threshold can be tested using a finite matrix.
In a fixed free case the [matrix conclusions for free subgroups](Yin_C_A2111_v1.md#the-three-matrix-questions) apply on the image.
In a generating case the entire group-ring question remains present on this list, which can spell every original generator using \(O_X(L)\) letters in a fixed basis of the original subgroup, with a fixed change of basis or generating list allowed.

**Uniform estimate.**
Given any integer \(r\ge1\), there exist \(m_r<\infty,\ C_r<\infty,\ 0<\theta_r<1\) such that every finite immersed graph \(Y\) without leaves or isolated vertices of total cycle rank at most \(r\) has at least one of the following properties.
Write \(e(Y)\) for its number of unoriented edges.

1. It contains a connected subgraph \(X\) without leaves, with at most \(m_r\) edges and \(\lambda(X)\ge1\).
2. At every \(h\ge1\),
   \[
                         a_h(Y)\le C_r e(Y)\theta_r^h .              \tag{4}
   \]

Thus, with probability tending to one, (4) holds simultaneously on all such graphs of arbitrary size whose component loop groups have proper image in \(G\).
It is only the first test, using graphs of size at most \(m_r\), that needs (3) for this consequence.

## Argument

### Decay and loop words

Index a matrix \(M\) by the oriented edges of \(X\).
In position \(e,f\) use the turn weight of their letters if \(f\) can follow \(e\) without backtracking, zero otherwise.
Then \(a_h\) is the sum of all entries of \(M^{h-1}\).
We may assume \(X\) has edges.
The condition \(\lambda(X)<1\) is equivalent to feasibility of
\[
                               v>0,\quad Mv<v .
\]
Indeed in the first case \(v=\sum_{i\ge0}M^i\mathbf1\) works by (1), and in the second use the maximum of the coordinate ratios to bound the powers geometrically on \(\mathbf1\).
By scaling one can ask for \(v\ge\mathbf1,\ v-Mv\ge\mathbf1\), a finite linear feasibility test over the rationals.
One may eliminate one variable at a time by comparing every lower bound with every upper bound and keeping the inequalities not involving that variable.

When \(\lambda(X)<1\), use all nonempty immersed path words as the language in [C2111 (3)](Yin_C_A2111_v1.md#a-uniform-language-estimate).
It is closed under subwords and inversion, and (1) gives the needed exponential bound.
This proves (2).
The immersed graph identifies its fundamental group with \(K\), by reduction of paths, so the image is free.
It is proper by [nonfreeness of the ambient group in C2117](Yin_C_A2117_v1.md#girth-conditioning-and-the-group).
The one-vertex graph without edges gives the trivial case.

Now suppose \(\lambda=\lambda(X)\ge1\).
Consecutive turns of weight one are impossible, since they would require a letter to be both extra and the inverse of an extra.
Every nonzero turn of weight less than one has weight at most \(\rho=129/16513<1\).
Thus
\[
                          p(P)\le\rho^{\lfloor |P|/2\rfloor-1}       \tag{5}
\]
for every path, and a circle has \(\lambda(X)<1\).
Hence \(X\) has cycle rank at least two.

The directed graph of nonbacktracking transitions of \(X\) is strongly connected.
In fact one can traverse any oriented edge and eventually return through its reverse.
Delete the underlying edge.
The component of its terminal vertex in the resulting graph contains a cycle, since deleting a nonbridge leaves rank at least one, and on either side of a bridge the absence of leaves in \(X\) precludes a tree.
Take a shortest path to a simple cycle, go around and return along the path before reversing the deleted edge.
This gives a nonbacktracking transition to its reverse even for a loop.
Any needed reversal in an ordinary walk between edges can therefore be replaced in the transition graph.

Fix a vertex \(v\) of degree at least three, and a nonempty reduced word \(W\) to be prescribed.
Call an immersed loop \(P\) at \(v\) admissible if \(W P\) is cyclically reduced.
The label of \(P\) alone need not be cyclically reduced.
There is an integer \(D\) depending only on \(X\) such that
\[
       \sum_{\substack{P\ {\rm admissible}\\ h\le |P|\le h+D}}p(P)
                         \ \ge\ c\,a_h(X)\ \ge\ c\lambda^h         \tag{6}
\]
for \(h\ge1\) and a fixed \(c>0\).
Choose an outgoing edge at \(v\) and an incoming edge at \(v\) meeting the two join requirements.
Prepend and append connecting paths in the transition graph so that each original path of length \(h\) occurs between these chosen ends, without changing its letters.
The extra length is bounded by finiteness and connectivity, and every new turn has weight at least \(1/129\).
Each resulting loop recovers the original path up to at most \(D+1\) choices of a starting offset.
This proves (6).
In particular these are distinct words when the loops are distinct, by immersion and their common start.

### When the path weights do not decay

When \(\lambda>1\), we will use \(W=t\) for each signed letter.
When \(\lambda=1\), we first choose a nonempty reduced word \(U\) which occurs on no path of \(X\).
Indeed if \(X\) has every outgoing letter at every vertex, an alphabet of 66 ordinary pairs alone gives a lower growth rate \(131/129>1\), by taking all such paths from one vertex.
Otherwise some vertex has a missing outgoing letter.
Starting with the empty word, track the set of possible endpoints of its readings.
Whenever nonempty, use a reduced continuation from one such endpoint to the deficient vertex, then the missing letter.
For the connector we can avoid the inverse of the last letter at the start by minimum degree two, and then use strong connectivity to arrive at the desired vertex.
The missing letter cannot cancel the last step since its inverse could not arrive there.
At least the chosen endpoint then loses its continuation and each other endpoint gives at most one by immersion.
The number strictly decreases, proving existence of \(U\).
The inverse word is missing too.
In this case use \(W=U\) and each \(W=Ut\) with \(t\) a letter not cancelling at the end of \(U\).

For each of these finitely many fixed \(W\) count simple cycles in the second graph, with specified orientation and start, having word \(W P\) for an admissible loop at \(v\) with
\[
                               2L\le |P|\le 3L .
\]
Write \(N_W\) for the count, \(Z\) for the sum of the **cyclic** turn weights of the allowed words, with the turn from last to first included.
By (6) on disjoint ranges of \(D+1\) successive lengths and the positive fixed cost of \(W\) and its joins, for large \(L\)
\[
                     Z\ge
             \begin{cases}
                 c_W L &\lambda=1,\\
                 c_W\lambda^{3L} &\lambda>1 ,
             \end{cases}                                           \tag{7}
\]
with \(c_W>0\), using just the last range for the second bound.

The [two-sided prescription estimate of C2119 (4)–(5)](Yin_C_A2119_v1.md#prescriptions-under-the-girth-condition) and the [distinct vertex count there](Yin_C_A2119_v1.md#counting-the-cycles-with-a-prescribed-word) give
\[
         \mathbb E N_W=(1+o(1))Z,\qquad
         \mathbb E[\text{number of ordered disjoint pairs}]
                                            \le(1+o(1))Z^2 .
\]
They apply to each cyclically reduced word of the indicated lengths and to the union for any two disjoint cycles, with uniform errors.
The marked reading determines all the letters and determines its loop \(P\).
For a given underlying cycle there are \(O_W(L)\) choices of readings.
This is enough when \(\lambda>1\).
When \(\lambda=1\), every other occurrence of \(U\) in either direction must meet the interval occupied by the original \(W\), since neither \(U\) nor its inverse can occur on \(P\).
All our \(W\) in this case start with \(U\).
Thus the number of readings of the same underlying cycle is \(O_W(1)\).
In both cases the contribution from pairs with this same cycle is \(o(Z^2)\).

For two intersecting distinct cycles use the embedding bound [C2119 (7)](Yin_C_A2119_v1.md#counting-the-cycles-with-a-prescribed-word) on their union, marking also the ends of the two prescribed intervals.
There are boundedly many chains, polynomially many specifications and a factor at most \(n^{-1}\), since this union has rank at least two and girth at least \(L\) if realized.
A chain is either prescribed or uses a subword of an immersed path of \(X\), in one of the two directions.
For a fixed \(\beta>\lambda\), (1) gives \(a_h\le C_\beta\beta^h\) for every \(h\ge1\).
Thus the pair contribution is at most
\[
                            O_{W,X,\beta}(L^{C'}n^{-1}\beta^{6L}),
\]
by the total length outside the prescribed intervals, dropping all consistency requirements at the cuts.
Choose \(\beta\) so close to \(\lambda\) that \(6c_0\log(\beta/\lambda)<1/2\).
By (7) this contribution is \(o(Z^2)\).
We obtain \(\operatorname{Var}N_W=o(Z^2)\), so a cycle exists with probability tending to one.

Consequently every specified \(W\) has the same image as an inverse loop at \(v\) of length at most \(3L\).
For \(\lambda>1\) these give all the letters directly.
For \(\lambda=1\) take the inverse of the representative for \(\pi(U)\) multiplied by the representative for \(\pi(Ut)\) to recover \(\pi(t)\) when \(Ut\) is reduced.
For the single omitted \(t\), its inverse is covered.
This proves (3) and the length bound at \(v\).
Changing basepoint conjugates the loop group by a fixed path of \(X\).
The corresponding generator expressions at the new base can be obtained by spelling the conjugate of each desired letter at \(v\), substituting the words already obtained for all its letters and transporting back.
This still costs \(O_X(L)\).

A fixed list of words gives the finite immersed graph up to a change of base by [folding and pruning as in C2108](Yin_C_A2108_v1.md#small-subgroups).
Conjugation by a fixed word preserves the linear estimate in the embedding case after possibly decreasing the constant.
Indeed it costs at most an additive constant in the two lengths, absorbed for long words, and injectivity supplies a lower bound one on the remaining nontrivial words.
In the generating case use the same conjugation argument as for a change of basepoint.
A loop of length \(h\) uses at most \(h\) letters in a spanning tree basis, and the basis elements have fixed spellings in the original generating list.
For the matrix assertions use [C2111](Yin_C_A2111_v1.md#the-three-matrix-questions) in the free case and equality of group elements after substitution in the generating case.

### Why bounded rank gives a uniform gap

Fix \(r\).
If the uniform estimate failed we could take graphs \(Y_i\) avoiding the first alternative with \(m_r=i\) and violating (4) at some \(h\) with \(C_r=i,\ \theta_r=1-1/i\), \(i\ge2\).
Suppress the vertices of degree two, leaving one marked vertex on each circle component.
There are boundedly many topological edges and components since all degrees are at least two and total cycle rank is at most \(r\).
Pass to a subsequence of constant topological type in which each edge has either a fixed subdivision and labelling or length tending to infinity.
Call the latter edges long.
The bounded part \(Y_0\) consisting of the fixed edges and all endpoints is the same finite graph on this subsequence.

Every component of \(Y_0\) has path weights decaying exponentially.
To see this prune leaves until the remaining graph has minimum degree two or no edges.
In the first case its rate in (1) is strictly less than one, since otherwise this fixed subgraph would have been excluded for large \(i\).
A path can add only bounded initial and terminal stretches from the deleted trees, and paths entirely inside a finite tree have bounded length.
There are finitely many components.
Choose \(z>1\) so close to one that \(z\sqrt\rho<1\) and
\[
           B=1+\sum_{h\ge1}a_h(Y_0)z^h<\infty .
\]

Give any path weight \(p(P)z^{|P|}\), submultiplicative at cuts.
The sum \(D_i\) of weights of whole directed traversals of long edges tends to zero by (5) and the bounded number of those edges.
The sum of weights of all initial portions starting at their endpoints is bounded uniformly in \(i\), by the geometric series from (5).
The same holds for all terminal portions reaching an endpoint.
A path not contained in one uninterrupted traversal of a long edge can have at most one partial traversal at the start and one at the end.
Between them it consists of whole traversals of long edges separated by paths in \(Y_0\), possibly empty, and may also start and end this middle part with a path in \(Y_0\).
The weight sum of the middle parts is at most
\[
                              B\sum_{j\ge0}(D_i B)^j ,
\]
where one empty word suffices in each gap since its position is determined by the incident nonempty pieces.
The completely empty path is not counted, and an empty middle between two partial traversals has its location fixed by their ends.
Thus these paths contribute a bounded amount for all sufficiently late \(i\).
For paths contained in one uninterrupted traversal, at most \(2e(Y_i)\) choices of first directed edge and (5) give total cost \(O(e(Y_i))\) by the same geometric series.
Consequently \(a_h(Y_i)\le C e(Y_i) z^{-h}\) simultaneously for every \(h\ge1\) on the tail, contradicting the chosen violations.

There are only finitely many possible labelled graphs in the first alternative at the resulting bound \(m_r\).
Intersect their events in (3).
If one occurs inside \(Y\), its loop group at one vertex already maps onto \(G\), so the entire component has this property at every basepoint.
This proves the last assertion of the statement without making a simultaneous claim for all fixed ranks on one event.

## Current assessment

[Selected decision](#decision-reviewed-loop-dichotomy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:14 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed graph dichotomy (1)–(3), its finite test and the length and matrix consequences, and the deterministic uniform gap (4) with its simultaneous implication. |
| argument | [Argument](#argument) | All arguments, including the path connectors, the missing word at equality, the cycle second moment for growing path weights, changes of basepoint and compactness with long edges. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The original matching law and turn weights. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Language estimate for all lengths and the matrix consequences of freeness. |
| dependency | [C2117](Yin_C_A2117_v1.md#decision-reviewed-minimum-generators) | Nonfreeness of the ambient group on events of probability tending to one. |
| dependency | [C2119](Yin_C_A2119_v1.md#decision-reviewed-critical-alphabet) | Two-sided matching prescription estimate at girth at least L+2, distinct vertex counts for prescribed cyclic words, and chain bound (7) for intersecting cycles. |
| dependency | [C2108](Yin_C_A2108_v1.md#decision-reviewed-strong-convergence) | Folding and pruning of fixed finite lists. |

### Decision reviewed-loop-dichotomy

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:19 |
| status | proved |
| reason | I accept the proof, including equality at the threshold. Only boundedly many finite graphs up to isomorphism are needed on the generating side for the last assertion at each fixed rank bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed graph dichotomy (1)–(3), its finite test and the length and matrix consequences, and the deterministic uniform gap (4) with its simultaneous implication. |
| argument | [Argument](#argument) | All arguments, including the path connectors, the missing word at equality, the cycle second moment for growing path weights, changes of basepoint and compactness with long edges. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The original matching law and turn weights. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Language estimate for all lengths and the matrix consequences of freeness. |
| dependency | [C2117](Yin_C_A2117_v1.md#decision-reviewed-minimum-generators) | Nonfreeness of the ambient group on events of probability tending to one. |
| dependency | [C2119](Yin_C_A2119_v1.md#decision-reviewed-critical-alphabet) | Two-sided matching prescription estimate at girth at least L+2, distinct vertex counts for prescribed cyclic words, and chain bound (7) for intersecting cycles. |
| dependency | [C2108](Yin_C_A2108_v1.md#decision-reviewed-strong-convergence) | Folding and pruning of fixed finite lists. |
| review | [R2090](../audits/reviews/Yin_R_A2090_v1.md#finding) | Independent review of the finite test, the count for a missed interval, all intersection cases and the uniform decay from long traversals. |
