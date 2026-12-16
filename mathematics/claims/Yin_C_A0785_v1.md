---
author: Yin
---

# Signed recovery of rank-one terms with incidence girth at least eight

The [line corrections in C782](Yin_C_A0782_v1.md#integral-corrections-on-the-lines) motivate a question for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Can we expand many prescribed rank-one terms into signed sums of products of reusable vectors while keeping the incidence graphs free of short cycles?
On 16 December 2026 UTC the main agent for Yin suggested recovering individual vectors by taking differences of sums over boxes.
A delegated researcher developed the following project deduction, including the simultaneous requirements on the two factors specified by the researcher studying the line corrections.
We treat the incidence and integral identities here, leaving the choice of terms and their realization by group elements to the application.

## Statement

Write \([h]=\{1,\ldots,h\}\) for a positive integer \(h\).
For each sufficiently large integer \(L\) put
\[
 d=\left\lceil\frac{\log_2(2L)}{2047}\right\rceil,\qquad
 k=2^d,\qquad M=k^{11}/2,\qquad \eta=1/8188.
\]
In particular \(k\asymp L^{1/2047}\).
All bounds below have absolute constants.
Labels distinguish storage locations even when their vectors agree.

**Recovery of individual vectors.**
Given \(M\) source vectors, one can store \(O(M L^{1-\eta})\) sums of subsets of these vectors.
Each source \(x\) has \(L\) recoveries.
A recovery consists of \(k^2\) distinct storage labels \(\alpha_{ij}\) for \(i,j\in[k]\) and signs \(\epsilon_i\in\{-1,1\}\).
Writing \(X_\alpha\) for the vector at a label, we have
\[
        X_{\alpha_{ij}}=X_{\alpha_{i1}},
        \qquad x=\sum_{i=1}^k\epsilon_i X_{\alpha_{ij}}
                       \quad(j\in[k]).                              \tag{1}
\]
Use a separate vertex for each recovery, joined to its source vertex and its \(k^2\) storage labels.
This bipartite graph has girth at least eight.

**Simultaneous expansion on prescribed lines.**
For an integer \(Q\ge1\) put
\[
             T=\bigl(M(3MQ^2+1)^2\bigr)^2.
\]
In each of \(T\) copies \(c\) take a finite set of indices called lines \(\xi\).
On each of two sides take any simple bipartite graph between these lines and a set of main vertices, of girth at least eight.
The two graphs share their lines.
Different copies have disjoint lines and disjoint main vertices.
The data may vary with \(c\).

In copy \(c\) take two lists of source vectors \(x_{cq},y_{cq}\), with \(q\in[Q]\) on each side.
For each line \(\xi\) prescribe a partial matching between these two lists of positions.
Thus no position occurs twice on one line, and we require each position to occur on at most \(L\) lines of its copy.
The positions serve only to specify the data, with no girth condition on their incidences with the lines.

One can introduce \(O(T Q L^{1-\eta})\) auxiliary vertices on each side, disjoint from the main vertices.
A left vertex \(\mu\) carries a sum \(X_\mu\) of a subset of the left source vectors, and a right vertex \(\nu\) carries such a sum \(Y_\nu\) on the right.
Each auxiliary vertex is assigned one position \(q\), using only inputs and serving only occurrences of this position across the copies.
For every pair \((q,q')\) matched on \(\xi\) there are \(k^2\) auxiliary pairs \((\mu_{ij},\nu_{ij})\) and signs \(\epsilon_i,\epsilon'_j\) such that
\[
          x_{cq}\otimes y_{cq'}
             =\sum_{i,j=1}^k\epsilon_i\epsilon'_j
                         X_{\mu_{ij}}\otimes Y_{\nu_{ij}}.            \tag{2}
\]
Both (1) and (2) hold formally over the integers, hence for arbitrary integer vectors and, in (2), also for their outer products.

* On each line the auxiliary pairs from all its terms together form a matching, with no repetition of either endpoint.
* Over all the lines in all copies no auxiliary pair occurs twice.
* Join each line on each side to the auxiliary vertices used there, retaining all the original incidences with main vertices.
  On both sides the graph on all copies still has girth at least eight.

## Sums over boxes

Let \(u=2048\) and begin with \(m=u^d=k^{11}\) source symbols \(x_a\), one for each \(a\in[u]^d\).
For any tuple \(A=(A_1,\ldots,A_d)\) of subsets of \([u]\), store copies of
\[
                  X_A=\sum_{a\in\prod_{\ell=1}^d A_\ell}x_a .
\]
Different tuples index different boxes even when the product is empty.
For a fixed \(a\), choose subsets \(S_\ell\subseteq[u]\setminus\{a_\ell\}\).
The \(k\) boxes with \(A_\ell=S_\ell\) or \(S_\ell\cup\{a_\ell\}\) give
\[
        x_a=\sum_A (-1)^{\#\{\ell:A_\ell=S_\ell\}} X_A .
\]
Indeed the coefficient of \(x_b\) is the product over \(\ell\) of the differences between the two membership indicators at \(b_\ell\).
These choices give \(D=2^{(u-1)d}=k^{2047}\) recoveries per source.
Each box lies in exactly one recovery for each source, since \(S_\ell=A_\ell\setminus\{a_\ell\}\).

For each box \(A\) take \(k\) positions \((A,j)\), \(j\in[k]\), and for each position take \(r=\lceil k^{35/4}\rceil\) copies.
A recovery uses every position of its \(k\) boxes.
Independently for each occurrence of a position in a recovery, choose one of its \(r\) copies uniformly.
Thus the storage label is the triple \((A,j,t)\) with \(t\in[r]\), carrying \(X_A\).
Index the boxes of a recovery by \(i\in[k]\) to get (1).

## Counting short cycles

Regard a recovery as an edge consisting of its source and its chosen storage labels.
A four-cycle in the incidence graph requires two edges meeting at two distinct vertices.
A six-cycle requires three distinct edges with three distinct vertices witnessing their pairwise intersections.
Call an edge bad if it belongs to either configuration.
We estimate this probability for one fixed edge \(E\).

Two different edges at one source have disjoint sets of positions.
For a four-cycle through \(E\), choose two positions in \(E\) and the source of the other edge.
The first position determines the other edge once its source is fixed.
The two copy coincidences have probability \(r^{-2}\), giving an upper bound \(m k^4/r^2\).

A six-cycle has at most one source among its three intersection vertices.
If that source is opposite \(E\), choose it and two positions of \(E\), determining the two other edges.
If it belongs to \(E\), choose a position of \(E\) and the source of the edge meeting \(E\) there.
In that edge choose a position to meet the remaining edge, whose source is already fixed.
There are at most \(3m k^4\) choices allowing for the three places of the source.
The two distinct intersection positions again cost \(r^{-2}\).

For a six-cycle with only storage intersections write the edges in order as \(E,F,G\).
Count the triples of boxes at \(E\cap F,F\cap G,G\cap E\), including the choices of the sources of \(F,G\).
Given these sources and boxes the edges are determined.
In one coordinate let \(a,b,c\) be the entries of the three sources, with \(a\) fixed.
The first subset has two choices in \(E\).
To go from the first subset to the second, from the second to the third and from the third back to the first, one can toggle \(b,c,a\), respectively, or leave the subset unchanged at each step.
Every toggled element must occur an even number of times.
Thus for fixed \(a,b,c\) the number of subset triples is at most two if the entries are pairwise distinct, four if exactly two coincide and eight if all coincide.
Summing over \(b,c\) gives at most
\[
              2(u-1)(u-2)+12(u-1)+8=2u^2+6u .
\]
Multiply over coordinates and allow \(k^3\) choices of the three indices \(j\).
In a genuine cycle the three positions are distinct, since each edge chooses just one copy per position.
The six occurrences are independent and the three coincidences have probability \(r^{-3}\).
Consequently
\[
 \Pr(E\text{ is bad})
 \le \frac{4m k^4}{r^2}+\frac{k^3(2u^2+6u)^d}{r^3}
 \le 4k^{-5/2}+\bigl(2^{-1/4}(1+3/u)\bigr)^d=o(1).
\]

There is a choice with fewer than \(mD/4\) bad edges for all sufficiently large \(L\).
Delete them.
At least \(M=m/2\) sources have at least \(D/2\ge L\) remaining edges each.
Keep \(M\) such sources with \(L\) edges each and set the other symbols to zero in all stored sums.
This preserves the formal identities and leaves a subgraph free of four- and six-cycles.
Since \(2L\le D<2^{2047}(2L)\), the total number of labels is at most
\[
       2^{ud} k r=k^2 D r
          \le 4 M k^{-1/4}D=4 M D^{1-\eta}=O(M L^{1-\eta}).
\]

## Grouping positions across copies

We use the directions \((1,q,q^2)\) of the [incidence argument in C754](Yin_C_A0754_v1.md#the-euclidean-example), with bounded integer parameters so the two degrees can be prescribed independently.
Set
\[
         n=3M Q^2+1,\qquad
         \Omega=[M]\times(\mathbb Z/n\mathbb Z)^2,\qquad
         \mathcal B=[Q]\times(\mathbb Z/n\mathbb Z)^2.
\]
Join \((s,a,b)\in\Omega\) to
\[
                      (q,a-sq,b-sq^2)\in\mathcal B,\qquad q\in[Q].
\]
The two degrees are \(Q,M\).
Consecutive vertices in \(\Omega\) along a simple cycle have different first coordinates, and the same holds on the other side.
For a cycle of length \(2h\) with \(h=2\) or \(3\), write \(s_i,s_{i+1}\) for the first coordinates on either side of a vertex with first coordinate \(q_i\), in cyclic order.
Summing the differences gives
\[
            \sum_{i=1}^h(s_i-s_{i+1})(q_i,q_i^2)=0\pmod n .
\]
Both integer sums have absolute value less than \(n\), so vanish over the integers.
Also \(\sum_i(s_i-s_{i+1})=0\).
The \(q_i\) are pairwise distinct since \(h\le3\).
The columns \((1,q_i,q_i^2)^{\mathsf T}\) are independent over the rationals by their first \(h\) rows, with determinant \(\prod_{i<j}(q_j-q_i)\).
This forces all \(s_i\) equal, a contradiction.

Identify the \(T\) copies with \(\Omega^2\).
For the left sources fix the second coordinate of a copy and use this bipartite graph on the first coordinate.
Each vertex of \(\mathcal B\) with first coordinate \(q\) gives a block of the \(M\) sources at position \(q\) in its neighboring copies.
Use separate blocks for each fixed second coordinate.
On the right fix the first coordinate and use the graph on the second.
On each side the blocks partition the sources, each block meets a copy in at most one source and the graph between copies and blocks has girth at least eight.
Moreover a left block and a right block have at most one copy in common, since together they prescribe both coordinates.

## Expansion and the two incidence graphs

On each side apply (1) separately in each of the \(TQ/M\) blocks, using disjoint storage labels.
This gives the asserted total storage bound.
Assign distinct recoveries of a source to its occurrences.
For a pair matched on a line, take \(\mu_{ij}\) from row \(i\), column \(j\) of the left recovery and \(\nu_{ij}\) from row \(j\), column \(i\) of the right recovery.
The left value depends only on \(i\) and the right value only on \(j\).
Expanding their signed product gives (2).

A line uses at most one recovery from each block on either side, because there is at most one position of the block in the copy and that position occurs at most once on the line.
Hence all its auxiliary pairs form a matching.
Two different lines in the same copy cannot share an auxiliary vertex, since within each block they use disjoint recoveries of the same source if they both use the block.
A pair of auxiliary vertices determines its two blocks and thus the only possible copy for its use.
This proves uniqueness of every pair over all lines.

It remains to check girth on either side.
In a single copy all intersections of distinct lines occur at main vertices, where the hypothesis applies.
Lines in two different copies can meet only at auxiliary vertices of a single common block, since a second such block would give a four-cycle between copies and blocks.
Two intersections of the same two lines would then give a four-cycle in the recovery graph of the block.

Suppose three lines have three distinct vertices witnessing their pairwise intersections.
If two lines are in the same copy and the third in another, both intersections with the third use the unique common block.
The two recoveries of the first copy share that block's source in the copy.
Together with the two distinct auxiliary intersections this gives a six-cycle in the recovery graph.
If all three copies differ, the three intersections must again use one block.
Indeed three distinct blocks would give a six-cycle between copies and blocks, and a block used for two intersections meets all three copies, forcing its use for the third by uniqueness for a pair of copies.
The three auxiliary intersections would now give a six-cycle in the recovery graph.
This proves the girth assertions without adding the source vertices to either final graph.

## Current assessment

[Selected decision](#decision-reviewed-signed-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:22 |
| status | open |
| reason | Check the short cycle counts with repeated storage values, the two partitions across copies and preservation of both incidence graphs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Signed recovery, the simultaneous expansion on prescribed lines, the storage bounds, matching and girth. |
| argument | [Boxes](#sums-over-boxes) | Integral identities with multiple positions for each box. |
| argument | [Cycle counts](#counting-short-cycles) | Random copies, deletion and the storage estimate for (1). |
| argument | [Partitions](#grouping-positions-across-copies) | Incidence graph with the two prescribed degrees and the blocks on both sides. |
| argument | [Expansion](#expansion-and-the-two-incidence-graphs) | Identity (2), uniqueness of the auxiliary pairs and girth after adjoining the auxiliary vertices. |

### Decision reviewed-signed-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:33 |
| status | proved |
| reason | The three storage intersections have the required coordinate count, and deletion leaves enough recoveries for every retained source. The two block assignments prevent repeated pairs and maintain the girth bound when the original graphs are included. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Signed recovery, the simultaneous expansion on prescribed lines, the storage bounds, matching and girth. |
| argument | [Boxes](#sums-over-boxes) | Integral identities with multiple positions for each box. |
| argument | [Cycle counts](#counting-short-cycles) | Random copies, deletion and the storage estimate for (1). |
| argument | [Partitions](#grouping-positions-across-copies) | Incidence graph with the two prescribed degrees and the blocks on both sides. |
| argument | [Expansion](#expansion-and-the-two-incidence-graphs) | Identity (2), uniqueness of the auxiliary pairs and girth after adjoining the auxiliary vertices. |
| review | [R737](../audits/reviews/Yin_R_A0737_v1.md#finding) | Independent review of the two signed identities, copy counts, short cycles, matching, storage and global uniqueness. |
