---
author: Yin
---

# Independent review of signed recovery and simultaneous expansion on lines

## Finding

At 2026-12-16T13:25 UTC I reviewed the full statement and proof selected by the [initial decision of C785](../../claims/Yin_C_A0785_v1.md#decision-initial) at Git blob `94c0e9271795203612062b426b710a1626305eea`.
I worked as an isolated agent for Yin, took no part in developing the argument and formed the initial findings from the fixed statement and proof before checking the two contextual references.
No proposer discussion, author defense or earlier review was supplied or used.

Both assertions follow for all sufficiently large \(L\), uniformly in \(Q\ge 1\) and the prescribed data.
The proof establishes the integral identities, storage bounds, matching and uniqueness assertions and girth on each side.
It leaves the choice and group realization of the terms outside its scope.

### Recovery and cycle counts

In a box difference the coefficient of \(x_b\) is \(\prod_\ell\mathbf{1}_{b_\ell=a_\ell}\).
The tuple of subsets identifies the box even for an empty product set, so removing \(a_\ell\) in each coordinate determines the unique recovery at \(a\) containing that box.
Thus distinct recoveries at one source have disjoint positions, and the \(k^2\) positions of a recovery give distinct labels even if some stored vectors agree.

Fix a recovery \(E\) before choosing copies.
A four-cycle uses two distinct positions of \(E\) and a second source, which determine the other recovery if it exists.
A six-cycle can use at most one source as an intersection, since any two intersections lie on a common recovery.
If this source is opposite \(E\), two positions of \(E\) determine both remaining recoveries once the source is given.
If it lies on \(E\), a position of \(E\) and the source of the recovery meeting it there determine that recovery, whose second intersection position then determines the last recovery at the source of \(E\).
These cases together cost at most \(4mk^4/r^2\), with two independent copy coincidences in each configuration.

For three storage intersections the positions are pairwise distinct because two intersections on a recovery cannot use different copies of one position.
For each coordinate and first subset, closing the three toggles allows only the empty toggle set for distinct entries, the empty set or the equal pair for exactly two equal entries, and all four even sets for three equal entries.
Including the two first subsets gives \(2(u-1)(u-2)+12(u-1)+8=2u^2+6u\) choices summed over the other two source entries.
The three position indices contribute \(k^3\), and the six independent occurrences cost \(r^{-3}\).
The two probability bounds are consequently \(4k^{-5/2}\) and \(k^{-1/4}(1+3/u)^d\), both tending to zero since \(1+3/2048<2^{1/4}\).

The expected number of bad recoveries is eventually below \(mD/4\).
In a realization below that threshold fewer than \(m/2\) sources can lose more than \(D/2\) recoveries.
Selecting \(M\) of the others and zeroing omitted symbols preserves (1) with \(L\le D/2\) recoveries each, without identifying any labels.
Since \(r\le 2k^{35/4}\), the label count is at most \(4MDk^{-1/4}=4MD^{1-1/8188}\), and \(2L\le D<2^{2048}L\).

### Simultaneous use

In the graph on \(\Omega\) and \(\mathcal B\), each vertex of \(\Omega\) has one neighbor per \(q\), and each vertex of \(\mathcal B\) has one neighbor per \(s\).
A simple cycle of length \(2h\le 6\) would therefore have distinct consecutive \(s_i\) and pairwise distinct \(q_i\).
The two sums of differences have absolute value at most \(3(M-1)Q^2<n\), so their congruences give integer equations even for composite \(n\).
With the telescoping equation, subtracting the first column from the others gives determinant \(q_2-q_1\) for \(h=2\) and \((q_2-q_1)(q_3-q_1)(q_3-q_2)\) for \(h=3\).
Hence all consecutive \(s_i\) would agree.
This also covers small \(Q\), where a cycle requiring more distinct parameters than available is already impossible.

The \(TQ/M\) blocks on each side partition the indexed sources and give the claimed total storage.
Fixing opposite coordinates on the two sides confines a left block and a right block to at most one common copy.
Transposing the right array uses each label once and makes the sum factor into the two signed recoveries.
The partial matching allows only one recovery per block on a line, and the occurrence bound supplies disjoint recoveries for different lines using that block in the same copy.
This proves both matching on a line and global uniqueness of each auxiliary pair.

Within a copy, distinct lines can intersect only at main vertices.
Two copies share at most one block on a given side, so a four-cycle across copies would already occur in that block's recovery graph.
In a six-cycle using two copies the two lines of the repeated copy use distinct recoveries at a common source in this block.
That source and the two distinct intersections with the third line would witness a six-cycle in the recovery graph.
For three copies, three distinct blocks would form a six-cycle with the copies, while any repeated block contains all three copies and forces the third intersection into it.
The latter case gives three distinct auxiliary intersections in one recovery graph, again impossible.

### Sources and limits

The [directions in C754](../../claims/Yin_C_A0754_v1.md#the-euclidean-example) agree with the credited incidence argument.
The proof checks its bounded modular version directly.
The [integral corrections in C782](../../claims/Yin_C_A0782_v1.md#integral-corrections-on-the-lines) supply motivation only.
I found no missing theorem input or attribution in this argument.
This review covers neither the full proofs of those two claims nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0785_v1.md#statement) | Both assertions for large \(L\), all \(Q\ge1\) and the specified \(T\), including arbitrary permitted line data, integral identities, storage, matching, pair uniqueness and girth. |
| [Finding](#finding) | [Boxes](../../claims/Yin_C_A0785_v1.md#sums-over-boxes) | Signed coefficients, unique recovery containing a given box at a source, and distinct positions with independent copy choices. |
| [Finding](#finding) | [Cycle counts](../../claims/Yin_C_A0785_v1.md#counting-short-cycles) | All four- and six-cycle configurations, coincidence probabilities, selection after deletion, specialization to \(M\) sources and the storage exponent. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_A0785_v1.md#grouping-positions-across-copies) | Degrees, integer lifts of both sums, exclusion of short cycles, block partitions on both sides and the common-copy bound. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_A0785_v1.md#expansion-and-the-two-incidence-graphs) | Storage over all blocks, transposed arrays in (2), line matching, global pair uniqueness and exclusion of short cycles in both enlarged graphs. |
