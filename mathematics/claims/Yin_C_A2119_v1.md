---
author: Yin
---

# At the critical alphabet size every omitted letter costs asymptotically one girth threshold

Take any 65 inverse pairs of ordinary letters in the [original matching law of C2106](Yin_C_A2106_v1.md#the-original-matching-law).
The sum of the turn weights of their reduced words at every positive length is exactly 130.
This is the case left open in [the alphabet table of C2117](Yin_C_A2117_v1.md#statement).
Nevertheless the selected letters generate the entire group.
A shortest spelling of any missing letter has length \((1+o(1))L\), where \(L\) is the threshold imposed on the graph girth.
This remains true uniformly for short words containing even one missing letter.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
For the upper bound we count simple cycles containing a prescribed interval of letters, directly under girth conditioning.
For the lower bound we instead count the distinct edges used in a filling of a group relation.

## Statement

Let \(\pi:F\to G\) be the quotient from the rose to the group obtained by killing the labels of graph loops.
Write \(T\) for the signed alphabet and \(S\) for any inverse-closed subset of 130 ordinary letters.
Use \(|W|\) for length of a reduced word in \(F\), and \(|g|_S,|g|_T\) for word lengths with the respective images in \(G\), allowing infinity off a generated subgroup.
Take natural logarithms and
\[
                 L=\lfloor c_0\log n\rfloor,\qquad
                 m=\lfloor(\log L)/100\rfloor .
\]
There is a fixed \(C\ge1\) such that, with probability tending to one, simultaneously for all these \(S\) the following hold.

* For any reduced \(T\)-word \(W\) and reduced \(S\)-word \(V\) with \(\pi(W)=\pi(V)\) and \(W\ne V\) in \(F\),
  \[
                          |V|\ge L-C\big(|W|+\log L\big).          \tag{1}
  \]
* For every reduced word \(W\) with \(|W|\le m\) using a letter outside \(S\),
  \[
         L-C(m+\log L)\le |\pi(W)|_S\le L+\lceil\sqrt L\rceil .     \tag{2}
  \]
  The upper bound is witnessed by a simple cycle on the second side.
* In particular \(\pi(S)\) generates \(G\).
  Each \(S\)-word of reduced length smaller than \(L-C\log L\) is nontrivial in \(G\) unless empty, and for all \(g\in G\)
  \[
          |g|_S\le (L+\lceil\sqrt L\rceil)
                                \lceil |g|_T/m\rceil                \tag{3}
  \]
  for large \(n\).
  Thus the entire group-ring problem for these groups in each Task is present on these alphabets even though all shorter nonempty reduced words up to the stated threshold survive.

Here \(n\) runs through the admissible sizes of the original model and its fixed \(c_0\) satisfies [Ope26f (2.5)](../literature/pdf/Ope26f.pdf#page=5).
These events may also be intersected with [the simultaneous event of C2116](Yin_C_A2116_v1.md#statement).

## Argument

### Prescriptions under the girth condition

Use the letter frequency \(\rho=129/16513\), the common pool size \(N=n\rho\) and maximum degree 132 on either side.
A prescribed pair is a specified oriented edge for one of the uniform matchings, counted only once including its reverse.
We use compatible lists of distinct prescriptions, meaning no slot is used twice and the vertex types allow the labels.
For any list of \(s=O(L)\) prescriptions, feasibility after girth conditioning is not assumed.
There is some fixed \(\delta>0\) such that
\[
  \mathbb P(\text{all prescriptions}\mid\text{girth}\ge L)
                        \le N^{-s}(1+O(n^{-\delta})).              \tag{4}
\]
Indeed [Ope26f, Lemma 2.2](../literature/pdf/Ope26f.pdf#page=5) gives the successive upper bounds
\((N-s-O(132^{2L+2}))^{-1}\) as long as the preceding list is feasible.
The strict inequality \(2c_0\log132<1\) absorbs all powers of \(L\) in the error.
An infeasible list has probability zero.

If the graph of the prescriptions has girth at least \(L+2\), the left side in (4) also has lower bound \(N^{-s}(1-O(n^{-\delta}))\), decreasing \(\delta\) if necessary.
Here is the reverse switching argument.
Condition on a feasible initial segment in the girth-conditioned law.
For the next pair \(x\to y\) the distance between \(x,y\) in the prescribed graph so far is at least \(L+1\), allowing infinity.
To bound the probability that the distance falls to at most \(L\) in the random completion, start from \(x\) and explore all neighbors needed up to distance \(L\).
Call every vertex in the initial prescriptions and both \(x,y\) old.
Use prescribed pairs whenever needed and reveal the other matches on demand.
At most \(O(132^{L+1})\) matches need be revealed.
At each new match forbid as the newly revealed endpoint any old vertex and any vertex already discovered in the exploration.
The conditional upper bound from Lemma 2.2 is valid after these additional reveals, in either direction.
Summing it over the forbidden vertices and then the reveals gives the bound
\[
                 O\big((s+2+132^{L+1})132^{L+1}/n\big)              \tag{5}
\]
for the probability of any forbidden reveal.
On its complement all new edges in the exploration attach fresh vertices, so no additional short path exists between old vertices.
We use (5) below.

For a completion with \(d(x,y)>L\), write \(x\to u,\ v\to y\) for the current pairs in that matching.
They are not prescribed.
Replace them by \(x\to y,\ v\to u\).
With the old two edges removed, a path of length at most \(L-2\) between \(v,u\) would give an old path of length at most \(L\) between \(x,y\).
Hence there is no new short cycle using only one of the two new edges.
For a cycle using both, the old remaining paths either connect \(x,u\) and \(v,y\), each at distance at least \(L-1\) after deleting the edges by the old girth, or connect \(x,v\) and \(u,y\).
In the latter case either path together with one old edge would already join \(x,y\) in length at most \(L\) if the cycle were short.
The completion thus stays in the conditioned space.
Given the output there are at most \(N\) preimages, by choosing the other new edge in that matching.
This gives a positive lower bound of \(N^{-1}\) times one minus the error (5) at each step, proving feasibility by induction and then the claimed product bound.

### Counting the cycles with a prescribed word

Use the second graph.
On this side the turn weight \(w(t,u)\) of C2106 is exactly the frequency of \(u\) at vertices carrying \(\bar t\) for \(u\ne\bar t\).
It is between \(1/129\) and one.
Fix \(W\) as in (2), put \(a=|W|\), and take lengths
\[
                        L+2\le h\le L+\lceil\sqrt L\rceil .
\]
Count oriented simple cycles of length \(h\) with a specified start having word \(W P\), where \(P\) is a reduced word over \(S\) of length \(h-a\), with no cancellation at either join around the cycle.
Let \(X\) be the total number over these lengths.
A given unoriented cycle can contribute at most one.
In fact the edges outside \(S\) form a nonempty set contained in an interval of length \(a<h/2\).
They have a unique longest gap around the cycle, allowing just one such edge.
The first and last outside occurrences determine the start for the fixed \(W\) in one direction.
Two opposite readings would make the nonempty reduced subword from the first through the last outside letter equal to its own inverse, impossible in \(F\).

For a cyclically reduced prescribed sequence of letters the number of ordered distinct vertex choices of the required types is
\[
           (1+O(h^2/n))N^h\prod_{\rm cyclic\ turns} w(t,u).
\]
Each turn has \(N w(t,u)\) choices before excluding previous vertices, and these counts are bounded below by \(N/129\).
The resulting prescriptions are distinct and compatible by reduction.
By (4) and its lower bound each list occurs with probability \((1+O(n^{-\delta}))N^{-h}\).
Take \(Z\) to be the sum of the products of cyclic turn weights over all allowed words and lengths.
Decreasing \(\delta\) to absorb polylogarithmic factors gives
\[
         \mathbb E X=(1+O(n^{-\delta}))Z,\qquad
                   c\sqrt L\,129^{-a}\le Z\le C'\sqrt L .           \tag{6}
\]
Indeed all internal turns of \(P\) cost \(1/129\).
There are 130 choices at its first position and 129 thereafter before imposing the two joins.
At most one choice need be removed at each end, and \(|P|\ge2\) for large \(n\).
The other \(a+1\) turns cost at least \(1/129\) each.
This proves (6) by multiplication.

The ordered pairs of disjoint cycles contribute at most \((1+O(n^{-\delta}))Z^2\) to \(\mathbb E X^2\), by the upper prescription bound for their union.
The union of two distinct simple cycles meeting at some vertex is connected, has no leaves and has cycle rank at least two by independence of the two cycles on first homology.
It has at most \(4L\) edges and girth at least \(L\) if realized.
By [C2114 (1)](Yin_C_A2114_v1.md#size-of-the-underlying-graphs) it has boundedly many chains.
Mark also the starts and ends of the two prescribed intervals \(W\).
There are polynomially many specifications of the unlabelled union with lengths, marks and the two walks in it, since each walk is simple.
Every chain either has prescribed labels from at least one of the occurrences of \(W\), or uses just letters in \(S\).

For later use the embedding bound [C2106 (2)](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) here is
\[
           C'' n^{v'-e}\prod_{\rm chains} p(w_i)                  \tag{7}
\]
for \(v'\) vertices and \(e=O(L)\) edges with boundedly many chains, with a constant depending on those bounds.
Here \(p\) uses only turns internal to a chain.
Indeed the vertex count gives factors \(Nw(t,u)\) at interiors and at most \(n\) elsewhere on the chosen side, and we now have (4) for all the prescribed edges.
For both sides the same argument applies with sides chosen per component and the upper turn weights on the first side.

In the intersecting pair count \(v'-e\le-1\).
Each chain summed over reduced words on \(S\) costs exactly 130, and each prescribed chain costs at most one.
Thus all these pairs contribute \(O(n^{-1}L^{C_2})\) for a fixed \(C_2\).
Including the identical pairs yields
\[
       \mathbb P(X=0)\le
       \frac{\operatorname{Var}X}{(\mathbb E X)^2}
                  \le O\big(129^a/\sqrt L+n^{-\delta}
                                     +n^{-1}L^{C_2}\big).
\]
The bound is uniform over \(W\).
There are \(O(16516^m)\) words to test and
\(\log(16516\cdot129)/100<1/2\).
Consequently with probability tending to one every required cycle exists.
Its label gives \(\pi(W)=\pi(P^{-1})\), proving the upper bound in (2).

### Why much shorter spellings are impossible

For (1) it suffices to consider distinct \(W,V\) with both lengths at most \(L\), taking \(C\ge1\).
Freely and cyclically reduce \(WV^{-1}\).
We obtain a nonempty cyclically reduced trivial word consisting, up to rotation, of at most one interval of unrestricted letters of length \(a'\le |W|\) and one interval of letters in \(S\) of length \(h'\le |V|\).
Indeed both words were reduced, so cancellation first removes common ends and may then proceed within a single remaining string.

Work on the [geometric event of C2114](Yin_C_A2114_v1.md#inputs-and-scale) and use a [reduced free picture as in C2106](Yin_C_A2106_v1.md#from-bounded-systems-to-one-arbitrary-word).
It has total inner length \(O(L)\), boundedly many inner boundaries and boundedly many interval pairs describing all arcs.
In particular **any arc with both ends on inner boundaries uses two different unoriented graph edges**, also if the ends are on one inner boundary.
This is the reduction property of [MD26, Definition 4.1 and Lemma 4.3](../literature/pdf/MD26.pdf#page=13).
Let \(\Delta\) be the graph formed by the union of the images of the inner boundaries, recording each edge just once.
It has \(E\ge L\) edges, since each inner boundary is nonempty and cyclically immersed, and \(E=O(L)\).
There are no leaves or isolated vertices.

As in [C2114, the equality data](Yin_C_A2114_v1.md#the-equality-data), there are polynomially many specifications of the unlabelled graph with chain lengths, the walks in it, the arc intervals and the two outer intervals.
Indeed take boundedly many chains by the cycle estimate there, marking also starts of walks.
Consecutive uses of a directed edge by one immersed walk are separated by at least \(L\) steps, so there are boundedly many traversals of chains.
Each interval and traversal can thus also be split at the endpoints of the other to give boundedly many intervals on the graph chains.
We have not recorded any outer letters.

Use just the signed equivalences of **edge positions in \(\Delta\)** obtained from inner-to-inner arcs, taking their transitive closure.
Ignore inconsistent signs since no actual picture realizes them.
A position in a singleton class has no occurrence paired internally by reduction.
Conversely a position with no such pairing is single.
Thus these single positions are whole intervals after boundedly many cuts, by projecting the inner ends of the paired intervals onto the chains.
Each is paired on every occurrence to the outer boundary.
There are at most \(a'+h'\) of them.
Split them into those with at least one match to the unrestricted outer interval, at most \(a'\) positions, and the rest, whose letters belong to \(S\).
This classification again uses boundedly many intervals.
For the latter type use that \(S\) is closed under letter inversion.

Apply (7) to the cut chains.
Its power of \(n\) is at most one by the minimum degree.
Unrestricted single positions cost at most \(16516^{a'}\) in all, and the other single intervals each cost at most 130.
On the remaining chains every signed class has size at least two, so the [weight bound of C2115 (4)](Yin_C_A2115_v1.md#a-count-allowing-intervals-subject-to-1) with zero singletons gives cost at most
\[
                        \exp(-0.002(E-a'-h')+O(1)).
\]
That bound is the calculation for the weights alone and requires no contraction for the alphabet \(S\).
Over all specifications for which
\[
                    h'<L-C(a'+\log L)
\]
the expected number of realizations is at most a fixed power of \(L\) times the maximum of
\[
            \exp\big((\log 16516)a' -0.002((C-1)a'+C\log L)+O(1)\big).
\]
Here the power of \(L\) depends only on the picture bounds for outer length at most \(2L\), irrespective of \(C\).
This tends to zero for a sufficiently large fixed \(C\).
Every violation of (1) gives a specification in this list, proving (1).
The count is an upper bound on the probability of such a picture on the geometric event, using the original girth-conditioned law for the expectations.

Apply (1) to a shortest spelling in \(S\) of a word in (2), necessarily different in \(F\), to get its lower bound.
Use \(W\) empty for the assertion about relations over \(S\).
For (3) split a shortest word into intervals of length at most \(m\), using (2) when an interval contains a missing letter and the interval itself otherwise.
There are only finitely many choices of \(S\) independently of \(n\), giving the simultaneous claims.
The new spellings preserve the actual group-ring entries at each sample and hence all the matrix quantities in the three Tasks.
No assertion about a fixed matrix template across samples is needed.

## Current assessment

[Selected decision](#decision-reviewed-critical-alphabet)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:08 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The case of 65 ordinary pairs left out of C2117, including (1)–(3) uniformly for all indicated words, graph witnesses and simultaneous generator sets. |
| argument | [Argument](#argument) | Conditioned probabilities including the reverse switch, all simple cycle counts, the short reduced filling estimate and passage to the two word metrics. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The original matching law, marked families of chains and reduced free pictures with distinct inner matches. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Bounded number of chains and walks in a short filling or cycle union and the geometric input with the linear cone length bound. |
| dependency | [C2115](Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | The signed weight bound (4) on nonsingleton classes. Only the weight calculation is needed here. |
| dependency | [C2116](Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous event through 62 arbitrary generators. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Section 2, the exact frequencies in the second graph, the strict bounds (2.5) and the upper switching estimate of Lemma 2.2. |
| dependency | [MD26](../literature/pdf/MD26.pdf#page=13) | Definition 4.1 (R2) and Lemma 4.3 for a free outer disk. |
| support | [C2117](Yin_C_A2117_v1.md#statement) | Remaining case of the alphabet table. No use of its branching estimates. |

### Decision reviewed-critical-alphabet

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:13 |
| status | proved |
| reason | I accept the proof of (1)–(3), including the reverse switch, the simple cycle witness and the lower bound for competing spellings. This settles the omitted row of the table in C2117. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The case of 65 ordinary pairs left out of C2117, including (1)–(3) uniformly for all indicated words, graph witnesses and simultaneous generator sets. |
| argument | [Argument](#argument) | Conditioned probabilities including the reverse switch, all simple cycle counts, the short reduced filling estimate and passage to the two word metrics. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The original matching law, marked families of chains and reduced free pictures with distinct inner matches. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Bounded number of chains and walks in a short filling or cycle union and the geometric input with the linear cone length bound. |
| dependency | [C2115](Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | The signed weight bound (4) on nonsingleton classes. Only the weight calculation is needed here. |
| dependency | [C2116](Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous event through 62 arbitrary generators. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Section 2, the exact frequencies in the second graph, the strict bounds (2.5) and the upper switching estimate of Lemma 2.2. |
| dependency | [MD26](../literature/pdf/MD26.pdf#page=13) | Definition 4.1 (R2) and Lemma 4.3 for a free outer disk. |
| support | [C2117](Yin_C_A2117_v1.md#statement) | Remaining case of the alphabet table. No use of its branching estimates. |
| review | [R2088](../audits/reviews/Yin_R_A2088_v1.md#finding) | Independent review of the entire argument, both conditioned probabilities, the second moment and the placement of unrestricted single positions in the reduced picture. |
