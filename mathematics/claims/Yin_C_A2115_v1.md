---
author: Yin
---

# Lifting short systems of equations with entire path languages fixed

A single immersed graph with two short loops can supply exponentially many different paths at the scale of the girth.
Recording the successive traversals of each loop would lose the estimate for [A0001](../tasks/Yin_T_A0001_v1.md#contract) on subgroups chosen after sampling.
Here one can fix every such path as a word in the free group throughout the lifting argument.
The count requires only the weight of the path language, and the length estimate for the selected positions is independent of the total length of the system divided by the girth threshold.

I obtained the proof for Yin on 27 December 2026 UTC along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
It uses the method of [C2114](Yin_C_A2114_v1.md#lifting-equalities-with-a-length-bound).
The new point is to trace a bounded number of identifications of intervals, even when the full classes of identified positions have arbitrarily large diameter.

## Statement

Take the [original matching law of C2106](Yin_C_A2106_v1.md#the-original-matching-law) with parameter \(n\), girth threshold \(L=\lfloor c_0\log n\rfloor\), signed letters \(T\), free group \(F\), quotient \(\pi:F\to G\) killing the labels of graph loops, and product \(p\) of the stated turn weights.
A language here consists of nonempty reduced words and is closed under inversion and taking nonempty contiguous subwords.
Fix \(B\ge1\) and \(0<\theta<1\).
There are \(\kappa,\alpha>0\) and \(D<\infty\) such that the following holds for any fixed \(C,J\ge1\).
At each \(n\) take a deterministic family of at most \(\exp(\kappa L)\) languages, each satisfying
\[
             \sum_{w\in\mathcal L,\ |w|=h}p(w)
                      \le L^B\theta^h\qquad (1\le h\le L).          \tag{1}
\]
There is no bound required here on the number of words at a given length apart from (1).

Consider finite systems of equalities \(\pi(P)=\pi(V)\) with both sides given by reduced words.
Require at most \(J\) equations, total length at most \(CL\), and at most \(J\) pieces in all, of the following two kinds.

* One may take any contiguous interval of any named string of letters, or the inverse of such an interval.
  Each position on each named string has its own name.
  Repeated uses of the same position use the same letter, inverted on reversal.
  We allow unused positions, gaps and arbitrarily long strings.
* One may take any word of **one common language** in the family.
  Every occurrence of such a piece will be kept literally.

The empty word costs no pieces.
Fresh unrestricted words can always use fresh strings.
All choices of data satisfying these bounds can be made after sampling.

With probability tending to one the following applies simultaneously to every such system.
Fix up to \(\alpha L\) additional named positions to be kept literally, and choose any list of at most \(sL\) named positions, allowing repetitions, with \(s\ge1\).
There is a substitution of words \(f_a\in F\) for the named positions \(a\), respecting inverses on reversal, such that

1. each word \(f_a\) represents the original letter in \(G\), and all the specified literal requirements hold,
2. the substituted equations hold in \(F\) itself, using **one** choice of \(f_a\) for all occurrences and all equations,
3. the sum over the chosen list satisfies
   \[
                   \sum_a |f_a|\le L\exp\big(D\log^3(2+s)\big).     \tag{2}
   \]

In particular the constants in (2) do not depend on \(C,J\).
The threshold for the probability estimate can depend on both.

One admissible family includes the languages of all immersed paths in all finite immersed graphs over the rose of \(F\) with minimum degree two, total cycle rank at most **62** and total size at most \(\epsilon L\) for a sufficiently small fixed \(\epsilon>0\).
The graphs may have several components.
Consequently all the corresponding fundamental groups still embed in \(G\) simultaneously, up to the usual change of basepoint.
For the last assertion about embedding at all lengths we will use the uniform language estimate of C2111.
It does not follow just by taking a separate high probability event for each fixed \(C\).

## Argument

### A count allowing intervals subject to (1)

Use Euler characteristic in the form of total cycle rank \(e-v+c\) for \(c\) components, \(v\) vertices and \(e\) unoriented edges.
Start with a graph of \(L\le E\le C' L\) edges without isolated vertices or leaves and of girth at least \(L\), with \(C'\) fixed.
It has a bounded number of chains by [C2114 (1)](Yin_C_A2114_v1.md#size-of-the-underlying-graphs).
Orient each chain in one direction, marking a point on a circle as needed.
Allow boundedly many additional cuts in these chains.

Use the following deterministic specifications, with all counts of cuts bounded by fixed constants.

* On a union of whole intervals of the chains, of total length \(u\), require that the successive labels on each interval be in a specified common language.
* On the other \(E-u\) positions specify any signed partition requiring the letters in each class to agree up to the prescribed inversions.
  Let \(b\) be the number of singleton classes here.

The specifications include the unlabelled graph.
The intervals can be split into boundedly many pieces of lengths at most \(L\).
There is a constant \(\sigma>0\) depending only on \(\theta\) such that, for \(\exp(o(L))\) specifications per language, with probability tending to one **every** realization as a subgraph in the sampled graph satisfies
\[
                               b\ge \sigma E.                       \tag{3}
\]
As in [C2106 (2)](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) the realization uses distinct vertices and edges, and we count using the remaining product of chain weights after cutting.
The exponent of \(n\) is nonpositive.

Indeed on the specified intervals use (1) at a cost of \(\exp(o(L))\theta^u\).
The remaining chains have total length \(E-u\).
By the [signed partition calculation in C2114](Yin_C_A2114_v1.md#the-probability-estimate) their total weight summed over labels is at most
\[
                   \exp\big(-0.002(E-u)+16b+O(1)\big).             \tag{4}
\]
The calculation of weights there uses only a bounded number of consecutive strings of reduced letters, with no lower bound on their lengths, and the prescribed signed classes.
In particular removing the language intervals introduces only boundedly many new ends.
In that calculation each class of size at least two splits into pairs and triples, the exceptional turns on these variables cost at most \(\exp(0.0012(E-u))\) for the nontrivial components and \(\exp(10^{-5}(E-u))\) for the isolated ones, and \(\log(129/\sqrt{16516})>0.0037\).
If \(E=u\) the remaining factor is one.
The condition of immersion at the new cuts can be dropped for this upper bound.
Put \(b_*=\min(0.002,-\log\theta)>0\).
For instance take \(\sigma=b_*/64,\ \kappa=b_*/4\).
The expected count of realizations with \(b<\sigma E\) for the entire collection is bounded by
\[
             \exp(-3b_* L/4+\kappa L+o(L)),
\]
using \(E\ge L\).
This gives (3) and permits decreasing either constant.

### Keeping the path choices out of the count

Use a distinct interval of terminal positions for every occurrence of a language piece.
These positions have their prescribed letters and are never changed.
Even identical language pieces need not have their positions identified.
For the named strings keep only the union of the intervals used, removing gaps without identifying distinct positions.
The original string lengths are irrelevant for this ordered union.
There are polynomially many specifications of the pieces up to renaming and suppressing gaps, since there are at most \(J\) pieces with \(O(CL)\) used positions.

For each equation reduce \(PV^{-1}\) freely and cyclically.
Since \(P,V\) are separately reduced, the cancellations use boundedly many pairs of intervals, removing common ends and possibly reducing the remaining single string cyclically.
Use the [free cone pictures of C2114](Yin_C_A2114_v1.md#inputs-and-scale) for all nonempty remaining words.
Each picture has total inner length bounded by a fixed constant times the outer length, with arcs pairing inverse letters in boundedly many pairs of intervals by the girth lower bound.
Use the union \(\Delta\) of the actual images of the inner boundaries in the sampled graph for the whole system.
An edge traversed many times is a single edge of \(\Delta\).
We can assume \(\Delta\) is nonempty for the counting argument.

As in [the equality data of C2114](Yin_C_A2114_v1.md#the-equality-data), \(\Delta\) has no leaves and has boundedly many chains.
Mark starts of walks as well.
Each boundary uses only a bounded number of traversals of chains, since any two occurrences of the same directed edge in an immersed walk are separated by at least \(L\) steps.
Indeed the segment between their initial points is a nonempty cyclically immersed closed path.
Consequently the graph, walks, arc pairings and cancellation intervals use only polynomially many specifications at fixed \(C,J\).
No actual values of language words are included in these specifications.

Use a new name for each edge of \(\Delta\), oriented along its chain.
The positions on the chains, on the compressed named strings and on the terminal intervals form a disjoint union of integer intervals of total size at most \(C'' L\), with a fixed constant \(C''\).
Split the arc and cancellation identifications at the preceding cuts.
This gives a bounded list of identifications of two intervals of positions, allowing overlaps, each either
\[
           i\longmapsto i+d\quad\text{with the same letter},
   \qquad  i\longmapsto d-i\quad\text{with inverse letter},           \tag{5}
\]
in their respective integer coordinates.
In fact passing to the inverse of a piece reverses both order and sign, as does pairing across an arc or cancellation.
One may also read these identifications backwards.
In length one use the orientation indicated by the sign.

Draw the undirected graph of these identifications on the positions, with one edge for each identified pair of individual positions.
Its components are the signed classes of all names, including terminals, with consistency of signs guaranteed by their actual letters.
Discard any inconsistent specifications.
An assignment which respects the identifications, retains every terminal letter and kills the words of closed paths of \(\Delta\) in \(F\) gives the required equalities in \(F\).
This follows separately for each picture by cancellation along the matched arcs, filling the inner boundaries freely.
If \(\Delta\) was empty it suffices to leave everything unchanged.

### Why bounded paths of identifications suffice

Take any nonempty union \(R\) of simple cycles in \(\Delta\), with \(E\) edges.
It is a union of whole chains, because the interior vertices of a chain have degree two.
In particular its choice requires only a bounded number of extra bits.
Call an edge of \(R\) available if its component in the identification graph contains **just that one edge of \(R\)** and contains no terminal position.
It may contain other names or edges of \(\Delta\) outside \(R\).

Choose an integer \(m\ge1\) so large that \(C''/(m+1)<\sigma/2\).
This choice can depend on \(C,J\).
Consider the following subset of the positions of \(R\),
\[
 \mathcal B=\{e\in R:\ \text{there is no other edge of }R
                    \text{ within identification distance }2m\}.
\]
It is a union of boundedly many intervals on the oriented chains.
Indeed every composition of at most \(2m\) partial maps in (5) or their inverses is defined on an interval, possibly empty, and is again of the displayed form.
Restrict the end to \(R\) and exclude equality of the final and initial positions.
On each pair of chains this takes at most a bounded number of cuts, since the fixed set of an interval isometry is empty, the whole interval or a point.
There are boundedly many such compositions.
Taking complements and intersections therefore gives the assertion.

Within \(\mathcal B\) take the positions at distance at most \(m\) from some terminal.
Call this set \(\mathcal B_T\).
By the same reasoning it splits into boundedly many intervals on each of which **one specified composition** maps the whole interval into a single terminal interval.
Indeed order the finitely many possible compositions and use the first applicable one on the successive intervals cut at all the ends of their domains.
By (5) the word on each such interval belongs to the language.
The statement uses closure under taking contiguous subwords and inverse words, and needs no information about the particular paths taken inside that language.

On \(R\setminus\mathcal B_T\) take the signed partition generated by pairs of its positions at distance at most \(2m\) in the original identification graph.
Every position outside \(\mathcal B\) has such a **different** partner, also outside \(\mathcal B\) by symmetry.
Thus the singleton positions of this partition are exactly \(\mathcal B\setminus\mathcal B_T\).
Everything required for (3) is determined by the polynomially many specifications and the choice of the language, independently of the actual letters.
It follows that \(|\mathcal B\setminus\mathcal B_T|\ge\sigma E\) simultaneously for every such \(R\).

For each position in \(\mathcal B\setminus\mathcal B_T\) which fails to be available, its component contains a terminal or a second edge of \(R\), necessarily at distance greater than \(m\).
Its closed ball of radius \(m\) therefore contains at least \(m+1\) distinct positions.
These balls are disjoint by separation through distance \(2m\).
There can be at most \(C'' L/(m+1)<\sigma E/2\) failures.
We have proved the deterministic conclusion on the high probability event,
\[
                 \#\{\text{available edges of }R\}
                                     \ge (\sigma/2) E.              \tag{6}
\]
The lower fraction is independent of \(C,J\), although the distance used to establish it depends on them.
No bound on the number of intervals in an entire signed class has been used.

### The simultaneous substitution

Set \(a=\sigma/2,\ \alpha=a/4\).
Use the [shortest cycle elimination of C2114](Yin_C_A2114_v1.md#deleting-edges) with (6) at each step.
Keep all identifications from before the first deletion.
Discard edges not lying on any remaining simple cycle for purposes of selecting a cycle.
This loses no closed path constraint, by splitting at repeated vertices and cancelling backtracks.
As long as a cycle remains, the union of such cycles has \(E\ge L\).
An available edge whose class contains no additional protected name can be replaced by the complementary path in a shortest simple cycle through it, with the same endpoints in the same order as that edge.
The complementary path involves no other occurrence of its class.
Substitute for that whole class with the required signs.
The actual value in \(G\) is preserved and every closed path constraint follows from those on the remaining graph by replacing traversals of the edge.
The number of independent cycles drops.
At the end assign the untouched classes their actual letters and apply the substitutions.
All names outside the system keep their original letters.

For clarity, keep the full chosen list in this calculation, with unused names retained as well.
While \(E>4sL/a\), avoid the whole list and the protected positions when choosing an available edge.
Thereafter at least \(aE/2\) choices remain after protection, and for list length \(M\) one has at most \(2M/(aE)\) occurrences of its class in the list of current variables.
A cycle of length \(l\) thus multiplies that length by at most \(1+2l/(aE)\).
In a range \(U/2<E\le U\) the sum of the \(l\)'s is at most \(C_3 U\log^2(2+U/L)\) with an absolute constant, by the spanning forest count in C2114.
Indeed the forest together with the deleted edges of length parameter at least \(h\) has girth at least \(h\) by the earliest deletion in each cycle.
Apply the cycle count there at \(h=2^j L\) and sum.
The dyadic ranges starting at \(4sL/a\) now give (2) with the required independence.

### Graphs of cycle rank at most 62

Here the distinction between ordinary and extra letters matters even in the last decimal places.
In the notation of [C2106](Yin_C_A2106_v1.md#the-original-matching-law), let \(\rho=129/16513\) and \(J_+\) be the three extra letters.
For a signed letter \(t\) put \(f(t)=z=374/125\) if \(\bar t\in J_+\), and \(f(t)=1\) otherwise.
For any set \(U\) of at most 123 reduced successors, the turn weights \(w\) satisfy
\[
  \sum_{u\in U}w(t,u)f(u)\le
   \begin{cases}
     (117+3z)/129+3\rho &\bar t\notin J_+,\\
     2+(118+3z)\rho      &\bar t\in J_+ .
   \end{cases}                                                       \tag{7}
\]
Indeed in the first case the three ordinary letters of weight \(z\) and the three extra letters maximize the possible increases above \(1/129\).
In the second there are at most two extra successors and at most three ordinary successors of weight \(z\).
The remaining successors cost at most \(\rho\).
The first bound is at most \(0.999995\), the second at most \(0.999995 z\), by substitution.

In a finite graph without leaves or isolated vertices of total cycle rank at most 62 the maximum degree is at most 124, by summing degree minus two in each component.
Immersion makes the successor letters distinct.
Consequently the weighted sum on paths with \(h\) letters is at most twice the edge count times \(z(0.999995)^{h-1}\), by iterating (7) from each oriented edge.
Counting words only once can only lower this bound.
Thus (1) holds for the stated graphs for large \(L\) with \(B=2,\ \theta=0.999995\).
There are at most polynomially many unlabelled types and subdivisions for \(\epsilon L\) edges, since suppressing degree-two vertices leaves boundedly many topological edges with a mark per circle.
Labelling costs at most \(16516^{\epsilon L}\).
Take \(\epsilon\) so small that the language count fits both the allowance above and the [uniform estimate (3) of C2111](Yin_C_A2111_v1.md#a-uniform-language-estimate).
The latter gives a linear lower bound on word length for all reduced path labels in these graphs.
In particular no nontrivial loop in one of the immersed graphs can represent the identity in \(G\), proving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-literal-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:48 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous lifting of systems with language pieces unchanged and selected length (2). The family of graphs of total cycle rank through 62 and the assertion for their fundamental groups. |
| argument | [Argument](#argument) | The uniform count (3)–(4), bounded interval compositions, disjoint balls, elimination and the two-state estimate (7). |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The law, expected count of embeddings by chains and the explicit turn weights. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Cone pictures, cycle rank estimate, signed class weight estimate including the exceptional turns and the shortest cycle elimination with the forest bound. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The simultaneous uniform language estimate for all lengths. |

### Decision reviewed-literal-paths

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:53 |
| status | proved |
| reason | I accept the joint substitution with the length bound independent of the total system parameters and the simultaneous path estimate through rank 62. The latter uses the all-length estimate of C2111. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous lifting of systems with language pieces unchanged and selected length (2). The family of graphs of total cycle rank through 62 and the assertion for their fundamental groups. |
| argument | [Argument](#argument) | The uniform count (3)–(4), bounded interval compositions, disjoint balls, elimination and the two-state estimate (7). |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The law, expected count of embeddings by chains and the explicit turn weights. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Cone pictures, cycle rank estimate, signed class weight estimate including the exceptional turns and the shortest cycle elimination with the forest bound. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The simultaneous uniform language estimate for all lengths. |
| review | [R2084](../audits/reviews/Yin_R_A2084_v1.md#finding) | Independent verification of the signed interval count, protection of terminal pieces, the uniform elimination and the strict contraction at 123 successors. |
