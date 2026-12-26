---
author: Yin
---

# Spreading a small singular space over every site still requires many vertex orbits

A delegated researcher for Yin developed the change of coordinates on 26 December 2026 UTC for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The [one-output obstruction](Yin_C_A1947_v1.md#statement) uses a cheap preimage at just one coordinate of [C1484](Yin_C_A1484_v1.md#prescribing-the-logarithms).
A cyclic sequence of four-dimensional orthogonal changes of coordinates can remove every such cheap coordinate on both sides, with bounded degree and no loss in order of magnitude of the normalized negative logarithm.
I checked this calculation and found an obstruction to the proposed coset realization.
The signed graph recovers the old cubic copies and a partition into finite sets of growing size.
A local version gives a quantitative lower bound on the number of errors even when comparing a window with additional output rows.

## Statement

### Spreading the small singular spaces

Take the boundedly invertible cubic biadjacency \(B\) of C1484 for the indicator of the first unit interval, with depth \(L\), size \(N\) and trace unit \(D\).
Use the group \(\Gamma\) there, left convolution, regular tracial state \(\tau\) and trace \(\mathrm t\) summed over matrix diagonals.
Write \(p=N^{-1}\mathrm t\,\mathbf1_{[0,e^{-L/2}]}(|B|)\).
The same value holds for \(B^*\) by polar decomposition.
By the integral approximation in C1484, \(p\ge D/(2N)\) for large \(L\), so \(Lp\) grows at least as a positive power of \(L\), while \(N\) is polynomially bounded in \(L\).

Set \(m=\lceil\log_4 N\rceil\ge2\), \(M=4^m\) and
\[
     \mathcal I=(\mathbb Z/m)\times\{0,1\}\times\{0,1,2,3\}^m .
\]
Write \(i=(s,b,x)\) and also treat \(x\) as an integer from \(0\) to \(M-1\).
Take the normalized Walsh matrix \(H\) on two bits, with entries \((-1)^{a\cdot c}/2\) indexed by \(a,c\in\mathbb F_2^2\).
Put \(F=\operatorname{diag}(1,1,1,-1)\), \(U_0=HF\).
Both \(U_0\) and \(U_0H\) have every entry of modulus \(1/2\), since \(HFH=I-2He_4 e_4^*H\) with \(e_4\) the last coordinate.
On \(\mathcal I\), let \(S\) send stage \(s-1\) to stage \(s\) by applying \(H\) to digit \(s\) of \(x\), applying also \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) to the bit \(b\) on the transition into stage zero.
Let \(U\) act within each stage \(s\) by \(U_0\) on digit \(s\).
Thus \(S^m\) acts at every stage by \(J\otimes H^{\otimes m}\) and \(S^{2m}=-I\).
The matrix
\[
       A=2U(I-S),\qquad A^{-1}=\tfrac14\sum_{r=0}^{2m-1}S^rU^*
\]
has exactly eight entries \(\pm1\) in each row and column, all others zero, with \(\|A\|\le4\), \(\|A^{-1}\|\le m/2\).
On the same stage and opposite bit, \(A^{-1}e_i\) has all \(M\) entries of modulus \(1/(4\sqrt M)\).
Only \(r=m\) reaches this block, and \(HU_0^*=HFH\) is flat in modulus.

Index the new coordinates by \((i,j,y)\in\mathcal I^2\times\mathbb Z/N\).
For fixed \(i,j\), put a copy of \(B\) there, with the old row of \(y\) indexed by \(y+x_i\) modulo \(N\), and the old column of \(y\) indexed by \(y+x_j\) modulo \(N\).
Here \(x_i,x_j\) are the respective integers in the two indices.
Denote the direct sum by \(B_0\).
Let \(A_1,A_2\) act by \(A\) in the \(i,j\) variables respectively and form
\[
                  C=A_1 B_0 A_2^*,\qquad n=|\mathcal I|^2N.
\]
Every row and column has exactly \(8\cdot3\cdot8=192\) occupied positions, each a single signed group element.
Indeed, for given endpoints the copy of \(B\) is forced by the first index at the input and the second index at the output.
The two \(y\) coordinates are unchanged on the outer steps, so there is at most one path.
In particular \(C\) is boundedly invertible, \(\|C\|\le48\), and \(\mathrm t\,\mathbf1_{[0,16e^{-L/2}]}(|C|)\ge np\) by pulling the small space of \(B_0\) back through \(A_2^*\).
The dimension is unchanged under a bounded invertible map and the norm on that inverse image is at most \(16e^{-L/2}\).
Thus \(n^{-1}\mathcal P_\Gamma(C)\le\log 48-pL/2\).

For either \(T=C,C^*\) and every coordinate vector \(e\) supported at the group identity,
\[
       \|\mathbf1_{[0,e^{-L/4}]}(|T|)e\|^2\ \ge\ p/(32m^2)
                   \qquad\text{for all sufficiently large }L .       \tag{1}
\]
Here and below use the following computation for (1).
For \(T=C^*\), set \(\pi=\mathbf1_{[0,e^{-L/2}]}(|B_0^*|)\) and \(Z=(A_1^*)^{-1}\pi\).
Then \(\|Z\|\le m/2\), \(\|C^*Z\|\le4e^{-L/2}\).
In \(\|Z^*e\|^2=\|\pi A_1^{-1}e\|^2\), the \(M\) terms at the same stage and opposite bit lie in different copies.
The row indices \(y+x_i\) there cover each old row at least \(\lfloor M/N\rfloor\) times.
The sum of the old diagonal masses is \(Np\), so
\[
                  \|Z^*e\|^2\ge\lfloor M/N\rfloor Np/(16M)\ge p/32 .
\]
For \(Q=\mathbf1_{[0,e^{-L/4}]}(|C^*|)\) we have \(\|(I-Q)Z\|\le4e^{-L/4}\).
Hence \(\sqrt{p/32}\le (m/2)\|Qe\|+4e^{-L/4}\), proving (1).
For \(T=C\), use the projection for \(|B_0|\) and \(A_2\) instead, with all old columns covered.
In particular every solution of \(Cw=e\) has norm at least \(e^{L/4}\sqrt{p/32}/m\), by projecting onto the indicated low output space, and the same holds for \(C^*\).

### Full restrictions and windows

Let \(\Delta=192\).
The signed bipartite graph of \(C\) has one copy of the group per row and column, with a term \(\pm g\) joining the input at \(h\) to the output at \(gh\) with the indicated sign.
Allow arbitrary changes of signs at vertices.
Every group acting freely on this graph by side-preserving permutations preserving signs up to these changes, if torsion-free, has **at least \(|\mathcal I|\) orbits on each side**.
The assertion also holds on any disjoint union of copies.
In particular a full finite-index restriction of a square matrix of size \(k\) on a torsion-free group, in the coordinates allowed below, can give \(C\) exactly only for
\[
                               k\ge 2m4^m .                          \tag{2}
\]
The graph with the two vertex sides and signs up to these changes determines the disjoint copies of the old unsigned cubic graph on group fibers.

Use [the coset windows of C1416](Yin_C_A1416_v1.md#the-realizations) over a subgroup \(H'\) of a torsion-free group \(G\).
Take an integral matrix \(Y\) with \(k\) input types on \(G\), and select finitely many left cosets for each input type.
Keep all output positions they meet.
In particular every occurrence of an input label acts into the window.
Use \(n\) inputs in total and \(n+q\) outputs.
Assume a matching of the \(k\) input types into distinct output types along nonzero entries of \(Y\), in particular allowing any injective \(Y\).
Thus \(q\ge0\).
For a full restriction of a square \(Y\) take all output cosets too, with \(q=0\) and **no matching hypothesis**.

Compare the window \(Z\) to \(C\) padded by \(q\) zero rows, in any common group containing copies of \(H'\) and \(\Gamma\).
Allow arbitrary row and column permutations and multiplication of individual rows on the left and columns on the right by signed group elements.
Let \(b\) be the number of input columns with any difference of group-ring coefficients.
There is an absolute \(c>0\) such that, if the least positive odd \(h\) with \(4^h>k\) satisfies \(h\le m\), then
\[
                   b+q\ \ge\ c n/k^2 .
                                                                    \tag{3}
\]
For full restrictions one has the stronger bound
\[
                          b\ \ge\ \frac{c n}{k(1+\log k)}.           \tag{4}
\]
Thus at bounded \(k\) even a vanishing fraction of changed columns with \(q=o(n)\) is impossible.
These statements also apply if an entire square section is kept with \(q=0\) under the matching hypothesis.
The coefficient sum of the absolute error is at least \(b\), and at least \(q\) for the windows keeping just the occupied rows.
If each output type of \(Y\) has at most \(R\) nonzero position and label pairs, one can replace \(b\) in (3) and (4) by \((\Delta+R)\operatorname{rk}(Z-C_{\rm pad})\), with summed regular rank in the common group.

The obstruction is specific to the indicated changes of coordinates and sections.
It does not rule out a realization after taking other combinations of rows or columns, or via a general invariant subspace of a group-ring operator.

## Argument

### Recovering the intermediate outputs

We prove the orbit assertion on the infinite signed graph itself.
The only facts about the old graph needed here are that it is simple, cubic and has no four-cycle, which follow for large \(L\) from [C1484](Yin_C_A1484_v1.md#statement).
In particular no two old output vertices have the same neighborhood, and likewise for inputs.

For \(i\in\mathcal I\) let \(S_i\) be the support of row \(i\) of \(A\), and \(T_i\) the support of its column \(i\).
A level is a stage and bit pair.
The forward transition increments the stage and toggles the bit only on entry into stage zero.
The levels thus form a cycle of length \(2m\).
For \(i\) on level of stage \(s\), \(S_i\) consists of all four choices of digit \(s\) on that level and on its predecessor, with the other digits unchanged.
In particular \(S_i\) determines the level and every digit except \(s\).
The set \(T_i\) consists of the four choices of digit \(s\) on that level and the four choices of the next digit on the next level, with the other digits unchanged in each case.
Consequently \(T_i\) determines \(i\) exactly, since the two varying digits are different.

Write an output vertex of \(C\) as \((i,j,y,u)\) with group coordinate \(u\in\Gamma\).
Its neighbors are input vertices \((i',j',z,v)\) with
\[
               i'\in S_i,\qquad j'\in T_j,
\]
where the old column at \((z+x_j,v)\) is adjacent to the old row at \((y+x_{i'},u)\).
The sign is the product of the signs at \(A_{i i'}\) and \(A_{j' j}\).
These descriptions follow from the unique path through the product in the construction.

Group outputs with identical unsigned neighbor sets.
We call each such set of outputs a class.
The two projections of a neighbor set onto the first and second indices are precisely \(S_i,T_j\), since each old row has neighbors.
Thus equality forces the same \(j\) and the same \(i\) up to its digit \(s\).
With one \(i'\) fixed the old neighborhoods then force equality of \(y,u\).
Conversely varying digit \(s\) of \(i\) changes none of the neighbors.
Every class therefore consists of exactly four vertices.
This reasoning applies within any disjoint union because each neighborhood is nonempty.

Fix a class.
For each of its neighboring inputs form the line of its four signs on the class, viewed in \(\mathbb R^4\).
The equivalence of lines and their orthogonality are invariant under permutations and changes of signs at all vertices.
The eight choices of \(i'\in S_i\) give eight different lines.
Within the present level or within its predecessor these are the columns of one orthogonal matrix up to scale and signs, from \(U_0\) or \(U_0 H\), respectively.
Between the two sets the absolute inner products for unit vectors are \(1/2\), by the entries of \(H\).
Thus one recovers at each class an **unordered pair** of sets of four lines by orthogonality.

For a fixed line the subset of neighboring inputs realizing it has 24 vertices.
Their first index is the single \(i'\) and their second indices give all of \(T_j\).
Equality of these subsets even across different classes therefore forces the same \(i',j\), then the same \(y,u\) by the old neighborhood argument.
The converse follows from the neighbor formula.
Hence each such subset occurs at precisely two classes, those reached by column \(i'\) of \(A\) in its level and the next.
It identifies one intermediate output \((i',j,y,u)\) of \(B_0\).
Swapping the two indices and the two sides gives the same construction for inputs, using \(B^*\).
Each edge of \(C\) determines one intermediate output and input by the two lines it uses.
Joining them and removing repetitions gives exactly the unsigned graph of \(B_0\), since the paths in the expansion are unique and every old edge expands.
This recovers the individual copies as connected components by connectivity in C1484.

### Finite sets of outputs visible in the graph

Make an auxiliary graph of the output classes by joining the two occurrences of every subset of 24.
Its two groups of four incident edges at a class are the edges to the next and to the preceding level, without a designated order.
For fixed \(j,y,u\) its vertices are the classes of \(i\) at each level, with the digit at the current stage omitted.
Two classes on consecutive levels are joined exactly when all their specified common digits agree.
In fact the two lists of digits then prescribe the one intermediate index \(i'\) witnessing the edge.
Thus on moving one level forward one can choose the previously omitted digit freely.
After traversing the \(2m\) levels every specified digit can have been set arbitrarily.
Consequently the classes for fixed \(j,y,u\) form a connected component, with no link to another such component.
Its union of output vertices has size \(2m4^m\).

These finite sets are intrinsic and are permuted under every allowed action.
If two distinct elements of one set are in the same orbit, a group element carrying one to the other preserves the set.
A positive power fixes a vertex, which is impossible for a free action of a torsion-free group.
This proves the orbit bound, with the input bound by transposition.

In a full restriction the lift by \(H'\) of the matrix on cosets is the original graph over \(G\).
Indeed the vertex on coset \(c\) with subgroup coordinate \(v\) corresponds to the vertex at \(u_c v\) for the chosen representative \(u_c\), by the label \(u_{g c}^{-1}g u_c\) for an occurrence of \(g\).
Right translations in \(G\) act freely, transitively within each vertex type.
Passing from the coefficient subgroup to a common overgroup merely takes disjoint copies, one per right coset.
The action can be taken simultaneously on all copies, choosing the same right translation in their original \(G\)-coordinates.
Coordinate changes are graph isomorphisms up to vertex signs.
Each connected set just recovered stays in a single copy of the full graph, since consecutive classes have common neighbors and so do vertices within a class.
There are at most \(k\) output types in that copy, proving (2).
For the same reason the scalar obstruction already follows from the four vertices of just one class.

### A local obstruction

Fix \(h=2d+1\le m\).
For a chosen output vertex take the \(h\) consecutive levels centered at its own level.
Consider the component of its class using only these levels in the auxiliary graph.
All digits outside the \(h\) stages are fixed, and each level has \(4^{h-1}\) classes, hence \(4^h\) output vertices, in the component.
Indeed no outside digit changes.
Traversing the interval to both ends and then to any prescribed level allows every digit except the final omitted one to be set on the last departure from its stage.
The stages in the interval are distinct.
Call the set of output vertices so obtained \(E\).
It has \(h4^h\) vertices, including \(4^h\) in its middle level.

Suppose that the graph of some group matrix on a torsion-free group contains this set with its local neighborhoods unchanged, by a consistent identification of vertices preserving the sides and signs up to vertex signs.
For precision, agreement of all incident edges, with no missing or extra terms, on the radius-eight neighborhood of \(E\) in the original bipartite graph suffices.
We claim that the \(4^h\) vertices on the middle level have distinct ambient output types.

The class and the partition of its incident edges by sign lines can be read locally in the ambient graph.
Any vertex with the identical neighbor set is at distance at most two, and vertices where the same subset of 24 occurs are also at distance at most two.
Checking the other members of their classes and their incident signs uses distance at most five.
One may use equality of full neighborhoods with edge multiplicities for this test on a graph with larger coefficients.
In the unchanged region all the terms seen have modulus one.
Thus even at the ends the eight auxiliary neighbors and the unordered pair of groups of four are the prescribed ones.

Suppose a right translation carries one middle vertex to another.
Both lie in the same ambient copy since \(E\) is connected by shared neighbors.
The translation sends the first class to the second.
At that class it preserves or reverses the designation of the two groups as forward and backward.
This choice propagates along every path in the interval from the first class.
Indeed the image of the next edge is determined to be in the corresponding group, and at its other endpoint the incoming edge determines the choice there, since it is in the opposite group to its group at the starting endpoint.
Inductively levels along the image path are the same signed offsets from the middle, or all their negatives.
In particular the path stays in the unchanged interval component, since the two initial classes are at the middle and each prescribed step stays within the interval.
This argument only uses local data at classes already reached.
When \(h=1\) only the starting class is needed.
The translation therefore sends \(E\) into itself and permutes it.
Freeness and torsion-freeness prohibit moving the chosen vertex to another one.
As translations connect all vertices of the same type in one copy, this proves the claim.

### Finding an unchanged interval

Work first with a matching of types.
For injective \(Y\) the matching exists by [C1416](Yin_C_A1416_v1.md#the-realizations), since any set of input types requires at least as many neighboring output types by trace dimension.
Write \(N_i\) for the selected input count of type \(i\) and \(M_i\) for the selected count of its matched output type.
A single group label gives a bijection on cosets, so
\[
           N_i\le M_i\le N_i+q,\qquad \sum_i N_i=n .
\]
Output types outside the matching have at most \(q\) positions in total.

Assume \(b+q<c n/k^2\) with \(c\) sufficiently small depending only on \(\Delta\).
Choose a threshold \(t\in[n/(4k),n/(2k)]\) outside all \([N_i,N_i+q]\), possible since their total length is at most \(kq<n/(4k)\).
Take \(I=\{i:N_i>t\}\), with \(N_*=\sum_{i\in I}N_i\ge n/2\), and take the corresponding matched output types.
Every occurrence from an input type in \(I\) goes into those output types, since the type it reaches must have at least \(N_i\) positions in the window.
The sum \(M_*\) of their row counts satisfies \(N_*\le M_*\le N_*+q\).

Each type in \(I\) has at least one unchanged column, as \(N_i>b\).
It follows that in the full group matrix on just these input and output types every column has exactly \(\Delta\) terms, all of modulus one.
Distinct labels in one entry give distinct position and subgroup label pairs at any selected input coset by the coset formula.
No terms are lost at the output boundary of the window.

There are at least \(N_*-b\) unchanged columns among the selected types.
All their incidences in the reference matrix go into the selected output types, and no row there receives more than \(\Delta\) of them.
Allow \(\Delta\) slots even for a row of the padding.
At most
\[
                         \Delta(q+b)
\]
of the slots have not been filled by these incidences.
Thus every selected output type has a row with \(\Delta\) such incidences, since \(M_i\ge n/(4k)>\Delta(q+b)\).
Its full degree from the types in \(I\) is at least \(\Delta\).
The selected type counts on the two sides are equal, and the column degrees are \(\Delta\), so every such output type has full degree exactly \(\Delta\).
In particular each row with its slots filled by unchanged columns has no additional neighbor even in the full graph on these types.

For a full restriction take all types from the start, \(M_i=N_i=n/k\) using any bijection of types.
The same reasoning works if \(b<c n/(k(1+\log k))\), since then \(n/k>\Delta b\).
It does not use a matching.

In the finite reference graph mark the at most \(b\) changed columns among the selected types and every row of the selected types with fewer than \(\Delta\) filled slots.
The total is at most \((\Delta+1)(q+b)\), and we can ignore the isolated padding when taking distances.
All remaining selected columns and rows agree on all their incidences with the full graph on the selected types.
Also any path from such a vertex to a vertex outside these types must meet a mark first.
There are at least \(n/3\) unmarked selected output vertices for sufficiently small \(c\).

At most a constant depending only on \(\Delta\) times \(q+b\) vertices are within distance ten of a mark.
Here distances can be taken in the finite graph before lifting, since the degree bound \(\Delta\) holds there as well.
After forgetting the group coordinate, each output index occurs in intervals \(E\) of at most \(h4^h\) choices of central output index.
Indeed each possible middle level fixes the set of \(h\) stages, all digits outside them are prescribed, and \(j,y\) stay fixed.
Thus at most
\[
                         C_\Delta (q+b) h 4^h
\]
centers are excluded by requiring their entire interval to stay at distance greater than ten from the marks.

For the least positive odd \(h\) with \(4^h>k\) we have \(4^h\le 16 k\) and \(h=O(1+\log k)\).
Taking \(c\) sufficiently small in either assumed inequality leaves an unmarked selected center whose whole interval meets the distance requirement.
Starting from this center, the shared-neighbor paths within \(E\) stay in the selected types since they cannot meet a mark.
The same is true of the radius-eight neighborhood.
Upon lifting, all those vertices and incident edges agree with the corresponding part of the full group graph on the selected types.
In detail, in the common coefficient group one uses the same coordinate identification on all unchanged columns and filled rows.
The lift of the coset window by \(H'\) sits inside the full graph on \(G\) by its representatives, and the lift to the common coefficient group gives disjoint copies of this embedding.
The signed coordinate changes permute vertices with possible sign switches.
Thus equality of all the indicated incidences gives exactly the consistent identification used in the local obstruction.
That obstruction requires at least \(4^h>k\) output types, a contradiction.
This proves (3) and (4).

Every changed column costs at least one integral coefficient unit, and each extra occupied row matched with the zero padding costs at least one as well.
For the rank version normalize each nonzero column of the error so the sum of the squared moduli of its coefficients is one.
This does not change rank, and the summed squared trace norm is \(b\).
In each row, Cauchy–Schwarz on at most \(\Delta+R\) terms followed by summation over rows bounds the squared operator norm by \(\Delta+R\).
Hence \(b\) is at most \((\Delta+R)\) times the error rank, as in [C1416](Yin_C_A1416_v1.md#rank-errors-with-arbitrary-integer-coefficients).
This completes the comparison.

In a full restriction the trace is multiplied by the subgroup index, since all copies of the coordinate at a coset have the same diagonal before restriction by right translation.
Thus a bounded-size exact realization with these bounded row degrees would have refuted the uniform lower bound by the estimate for \(C\).
The orbit count stops this construction despite the absence of a cheap individual output.

## Current assessment

[Selected decision](#decision-reviewed-orbit-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:49 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full sparse construction, all diagonal masses and logarithmic loss, recovery of the original graph and orbit and error bounds in coset realizations. |
| argument | [Argument](#argument) | Cyclic Walsh factors, small spaces on both sides, classes and signs, bounded intervals of levels, matching and incidence counts, and the rank comparison. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Invertible cubic graph covers of growing girth, connectedness, size and the prescribed negative logarithmic list. |
| dependency | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Coset matrix convention, matching from injectivity and the sparse column normalization comparison. |
| support | [C1947](Yin_C_A1947_v1.md#statement) | Earlier single-output obstruction for the cubic input. |

### Decision reviewed-orbit-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:56 |
| status | proved |
| reason | I accept the proof after R1945. Both quantitative error bounds (3) and (4) assume that the least positive odd h with 4^h greater than k satisfies h at most m. The exact orbit bound (2) is independent of that additional restriction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full sparse construction, all diagonal masses and logarithmic loss, recovery of the original graph and orbit and error bounds in coset realizations. |
| argument | [Argument](#argument) | Cyclic Walsh factors, small spaces on both sides, classes and signs, bounded intervals of levels, matching and incidence counts, and the rank comparison. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Invertible cubic graph covers of growing girth, connectedness, size and the prescribed negative logarithmic list. |
| dependency | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Coset matrix convention, matching from injectivity and the sparse column normalization comparison. |
| support | [C1947](Yin_C_A1947_v1.md#statement) | Earlier single-output obstruction for the cubic input. |
| review | [R1945](../audits/reviews/Yin_R_A1945_v1.md#finding) | Independent review of the construction and low masses, the two graph recoveries, exact orbits, intervals, error bounds and direct inputs. |
