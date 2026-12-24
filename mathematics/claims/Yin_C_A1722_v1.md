---
author: Yin
---

# Three nonperiodic orbits suffice with nonnegative partial permutation matrices

For pencils with partial permutation coefficients the two-orbit bound is followed immediately by the full determinant problem.
The construction uses only two letters.
The matrix of the first letter has square zero and that of the second has cube zero.
For complex rank, allowing weights on the same kind of graph gives the corresponding reduction.

I developed the construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
It locates the boundary of [C1721](Yin_C_A1721_v1.md#statement) for these sparse coefficients.

## Statement

Take a square matrix \(B\) of size \(s\ge1\) over a marked finitely generated torsion-free group \(K\), specified by a fixed integral word template.
One can embed \(K\) in a torsion-free group \(\Gamma=\langle a,b\rangle\) with a homomorphism to \(\mathbb Z\) taking \(a,b\) to \(-3,2\), respectively.
A finite presentation for \(K\) gives one for \(\Gamma\).
One can construct
\[
             T=I-Pa-Qb,\qquad P^2=Q^3=0,
\]
with \(P,Q\) partial permutation matrices, meaning zero-one matrices with at most one one per row and per column.
They have the following additional properties.

* The number \(b_l\) of words of length \(l\) with nonzero product of \(P,Q\) satisfies \(b_l=3l+O(1)\).
  Every surviving word extends indefinitely in both directions, and there are exactly three nonperiodic orbits of such two-sided words.
  The map \(c\mapsto P^*cP+Q^*cQ\) has spectral radius one.
* Over \(\mathbb Z\Gamma\) there are matrices \(L,R\) invertible over that ring and integers \(i,j\ge0\) such that
  \[
                          L T R=I_i\oplus B\oplus0_j.                \tag{1}
  \]
  The sizes, coefficients \(P,Q\) and bounds on the norms of the changes and their inverses depend only on the template, including the number of marked generators.

For complex input the same holds over \(\mathbb C\Gamma\) with nonzero complex weights allowed in place of ones in \(P,Q\).

Thus individual and fixed-template uniform finiteness of the omitted-zero logarithmic determinant over torsion-free groups are equivalent to the corresponding tests for the indicated integral pencils.
For integer complex rank on finitely presented torsion-free groups the weighted pencils suffice.
By C1721 the conclusions of integer rank and uniform logarithmic lower bound already hold for at most two nonperiodic orbits with subexponential growth.

## Argument

### A matrix with nonnegative letter counts

Take the embedding [C1719](Yin_C_A1719_v1.md#statement) with generators \(g,h\) of inverse cubes and respective heights \(-1,1\).
Use the [linearization of C1720](Yin_C_A1720_v1.md#linearizing-the-input) to obtain \(A=A_0+A_g g+A_h h\) equivalent to \(B\) with identity summands, with both letter matrices nonzero.
For integral input separate each coefficient matrix into its positive and negative parts, entry by entry, so \(A=A^+-A^-\) with nonnegative letter counts including the identity.
Use
\[
                   J=\begin{pmatrix}A^+&A^-\\ I&I\end{pmatrix}.
\]
Eliminating the last block gives \(A\) and an identity by integral shears.
For complex input set \(A^+=A,\ A^-=0\).
Write the \(k\)-square matrix \(J\) as a list of terms, each specifying a row, a column, one of \(e,g,h\) and a nonzero weight.
Use repeated terms with weight one for nonnegative integers.
Every label \(e,g,h\) occurs.

### Cycles for rows and columns

We describe edges in order of action on a column, so their group labels multiply with the last step on the left.
Take one directed cycle for each column of \(J\) and a separate directed cycle for each row.
On each cycle repeat the pattern
\[
                              g\,g\,g\,h\,h\,h
\]
with edge weights one, using enough repetitions for a distinct position just before a \(g\)-run for every term attached to that cycle, and at least one repetition.
Each such period has group product \(h^3g^3=e\).
For a term from column \(c\) to row \(r\) add a path from its chosen position on the column cycle to its chosen position on the row cycle.
Give it private interior vertices and the following sequence of labels.
\[
 \begin{array}{c|c}
       \text{term label}&\text{labels in action order}\\ \hline
       e & h^3 g^3\\
       g & h^3 g^4\\
       h & h^4 g^3
 \end{array}
\]
Powers in the second column mean repetitions.
Their group products are the designated labels by \(g^3 h^3=e\).
Place the weight of the term on an interior edge and use weight one elsewhere.

Take identity minus the labeled adjacency matrix, with targets in the rows.
Eliminate the interiors of the added paths and all but one designated cutting position just before a \(g\)-run on each cycle.
The deleted subgraph is acyclic since paths run only from column to row cycles and each cycle has been cut.
Its identity minus adjacency has a finite geometric inverse.
The remaining terms are the products along all paths between retained vertices with no retained interior vertex, by the Schur complement.
Each full turn gives identity, canceling its diagonal entry.
Each crossing gives its term in \(J\), since both intervening portions of cycles are whole numbers of periods.
There are no other paths.
Consequently the remaining matrix with row cycles listed first is
\[
                        \begin{pmatrix}0&-J\\0&0\end{pmatrix}.
\]
Permuting columns, changing signs and reducing \(J\) gives (1) with identity and zero summands.

### Making the two coefficients nilpotent

Put \(b=g^{-1}h,\ a=g h^{-1}g\).
Then \(g=ab,\ h=ab^2\), so these are generators with the stated heights.
Replace each step of the old graph by a path with the following labels in action order.
\[
                        g\longmapsto ba,\qquad
                        h\longmapsto bba .                           \tag{2}
\]
Where two steps leave one vertex, share the first \(b\) edge.
Where two steps enter one vertex, share the last two edges \(ba\).
Give all shared edges weight one.
The weighted interior edges of the added paths have neither sharing, and their weights are used once on the replacing paths.

Indeed the only forks are on column cycles, where the possible old labels are \(g,h\), and the only merges on row cycles, also with labels \(g,h\).
No old edge goes directly from a fork to a merge.
After a shared first edge the two continuations start with \(a,b\), respectively.
Just before a shared final pair the \(g\) path is already at its old source and the \(h\) path has one preceding \(b\) edge.
At this junction the old source of the \(g\) step lies inside an added path, with its previous step ending in \(a\).
It has no other outgoing edge.
The two inputs to the junction therefore have distinct labels \(a,b\).
This describes the identification also when the length two path is the entire shared suffix.
All remaining vertices have at most one incoming and one outgoing edge.
Thus the two coefficient matrices on the expanded graph have the required separate row and column restrictions.

The graph still consists of disjoint directed cycles with paths from column to row cycles.
A crossing now leaves just after the common initial \(b\) and joins just before the common final \(ba\).
It still has private interior vertices as the old crossing had at least six steps.
Cut each cycle at the same old boundary position as before, between an \(h\)-run and a \(g\)-run.
This lies outside the interiors of the shared portions.
Paths from cut to cut with no internal cut are unchanged except for the substitution (2), since the choice at a fork is made one edge later and the two paths at a merge join two edges earlier.
In particular the final two steps up to a row boundary are included in the product whether or not they are shared.
The same acyclic elimination on the expanded graph proves (1) directly.
All auxiliary inverses and changes are obtained by finite sums and products with the given weights and group labels, giving the uniform bounds and preserving integrality as asserted.

### Counting the orbits

Every finite directed path extends indefinitely at both ends, either along cycles or by completing one crossing and continuing around the cycles on its sides.
Every doubly infinite path label sequence is a shift of the encoding (2) of a path label sequence in the old graph.
Indeed one either stays on a cycle or makes a single crossing, for which the shared initial and final edges restore precisely (2).
Thus no adjacent \(a\)'s or three consecutive \(b\)'s can occur, proving \(P^2=Q^3=0\).

For each label word in action order there is at most one path with that word from any given position.
Its coefficient is nonzero, so there is no cancellation and the path words are exactly the surviving matrix words up to reversal.
Conversely a two-sided sequence all of whose windows are path words comes from a two-sided path, by taking a subsequence of longer and longer centered realizations successively constant on each fixed finite interval.

In the old graph the two-sided sequences on cycles form a single periodic orbit.
Each crossing inserts an \(h\)-run and a \(g\)-run, extending the two neighboring runs of length three.
The resulting exceptional pair of lengths is \((6,6),(6,7)\) or \((7,6)\), with all other lengths three.
All three occur and specify distinct nonperiodic orbits independently of the chosen cycles or the numbers of complete periods.
The encoding preserves this classification because the letters \(a\) delimit the blocks and the number of immediately preceding \(b\)'s recovers \(g\) or \(h\).
It also preserves periodicity in both directions.
Reversal preserves the number of shift orbits.
Each nonperiodic orbit supplies at most \(l+O(1)\) windows of length \(l\), since the tails are periodic.
Thus the growth is subexponential and [C1715 (2)](Yin_C_A1715_v1.md#statement) gives \(b_l=3l+O(1)\), as all words extend in both directions.

The coefficient of a path has modulus uniformly bounded because it uses at most one weighted crossing.
The sum of squared Hilbert–Schmidt norms of all products of length \(l\) is therefore \(O(l+1)\), and is at least one by a path on a cycle.
This sum is the trace of the \(l\)-th iterate of the positive map applied to identity.
As in [C1720](Yin_C_A1720_v1.md#counting-actual-products), positivity bounds the norm of the iterate by twice the norm of its value on identity, giving spectral radius one.

Finally (1) transfers rank by an integer shift.
By [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) the omitted-zero logarithmic integral changes by at most a constant depending on the template, including simultaneous negative divergence.
The group trace on the input is unchanged by the embedding by right coset decomposition.
As in [C1720](Yin_C_A1720_v1.md#rank-and-logarithm) the constructions are uniform in the marking for a fixed template.
One can first restrict to a finitely generated support subgroup for the individual question, and pad a rectangular matrix by zeros for the rank question.
This proves the stated reductions.

## Current assessment

[Selected decision](#decision-reviewed-three-orbits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:12 |
| status | open |
| reason | The junctions, exact transfers and counting statements await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal tests at three nonperiodic orbits with partial permutation coefficients of square and cube zero. |
| argument | [Argument](#argument) | Separate cycles for rows and columns, weighted crossings, shared path segments and orbit count. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Embedding, marked words and effective finite presentation. |
| dependency | [C1720](Yin_C_A1720_v1.md#decision-reviewed-two-orbits) | Initial positive-word linearization and the argument transferring the quantifiers. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Orbit formula (2). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) for bounded changes. |
| dependency | [C1721](Yin_C_A1721_v1.md#decision-initial) | Positive side of the threshold for at most two nonperiodic orbits. |

### Decision reviewed-three-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:15 |
| status | proved |
| reason | The two-letter expansions preserve all paths between cuts, and the three possible exceptional pairs of runs remain distinct. R1682 verifies the construction and reductions. R1681 covers the positive bound through two orbits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal tests at three nonperiodic orbits with partial permutation coefficients of square and cube zero. |
| argument | [Argument](#argument) | Separate cycles for rows and columns, weighted crossings, shared path segments and orbit count. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Embedding, marked words and effective finite presentation. |
| dependency | [C1720](Yin_C_A1720_v1.md#decision-reviewed-two-orbits) | Initial positive-word linearization and the argument transferring the quantifiers. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Orbit formula (2). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) for bounded changes. |
| dependency | [C1721](Yin_C_A1721_v1.md#decision-reviewed-periodic-semisimplicity) | Positive side of the threshold for at most two nonperiodic orbits. |
| review | [R1682](../audits/reviews/Yin_R_A1682_v1.md#finding) | Independent inspection of the three-orbit construction and transfers, conditional on C1721 for the comparison. |
