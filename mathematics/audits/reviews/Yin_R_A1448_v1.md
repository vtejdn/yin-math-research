---
author: Yin
---
# Realizing prescribed entries of an inverse cubic biadjacency

## Finding

At 2026-12-23T22:06 UTC I found the full statement of [C1489 v1 as submitted](../../claims/Yin_C_A1489_v1.md#decision-initial) proved, including the cover consequence.
I was the independent reviewing agent for Yin and took no part in developing the argument.
I first read the fixed submission and the relevant prerequisite arguments in isolation, without prior findings, proposer discussions or defenses.

The sum condition is necessary even if different distinguished columns share incident rows.
The determinant and cofactor estimates hold because deleting a row and a column cannot increase the operator norm, and \(d/|\det C|\le1\) by divisibility.
Multiplication by \(C\) identifies the first lattice quotient with \(\mathbb Z^N/C\mathbb Z^N\), of order \(|\det C|\) by comparing the volumes of fundamental domains.
The projected quotient contains the classes of all selected inverse columns restricted to the distinguished coordinates and hence their integer span modulo \(\mathbb Z^k\).
The sum condition puts \(\mathbb Z^k\) in that span before passage to the quotient, proving exactly the divisibility in (4).

For sufficiency I checked the count with arbitrary signs and zero entries.
The three definitions per input are present even when a whole column of \(W\) vanishes.
Each nonzero integer multiple costs a bounded number of operations per binary digit, including repeated uses of one coordinate in doubling.
There is a fresh pivot for each new coordinate and just \(k\) final rows, giving a square system of size and total occurrence count \(O(L)\).
The added pairs connect every surviving vertex through the fixed row and auxiliary column.
Each split consumes one unit of excess on its side without increasing the other excess, and its connecting path survives deletion of the inputs.
The inputs retain degree three, so none is duplicated or used to complete a deficient degree.

The two path parities give opposite signs, and the five-by-five block has determinant \(9\) and vanishing first inverse diagonal entry.
Hence completion adds only \(O(L)\) vertices and changes no coefficient after elimination.
For the last links I checked the reflection word bound and two-group argument in C1484.
Starting at \((1,1,1)\), each successive letter of a reduced word strictly increases the largest coordinate.
Every entry of the difference from the identity is bounded in absolute value by \(5^g+1\) for length at most \(g\), so reduction modulo the next larger power of two detects every such nonempty word.
The two-group action would force a nonzero binary adjacency kernel to contain the constant one vector, impossible in odd degree.
Edge transitivity then gives inverse entry \(1/3\), becoming \(1/2\) by the single-edge deletion formula.
Each link stays connected and a cycle crossing it traverses at least \(g-1\) internal edges.
Separate links give distinct incident rows, preserve connectivity after deletion and multiply side size by \(1+3l_g\) with \(l_g\le\exp(O(g))\).

The essential point is that every eliminated column is constant in \(z\).
For a pivot block \(D\) with upper coupling \(U\), clearing that block above uses the constant multiplier \(UD^{-1}\), even when its equations contain a marked input.
The link variable is on the old column end, so the common factor is \(-1/2\) and this multiplier stays constant.
Undoing a column split eliminates an auxiliary duplicate by its equality row.
Normalizing and clearing the pivot rows thus gives the same left transformation at \(z\) and at \(\mathbf1\).
The upper left block of the product is \(M(\mathbf1)^{-1}M(z)=M(z)/d\), independently of the lower left block.
Each marked occurrence has coefficient one at its own row in the final graph, which recovers every requested entry.
This includes \(k=1\) with no positivity assumption on the triple.
The bound on \(L\) and \(H\le3^N\) yield both orders for fixed \(g,k\), with \(N\ge1\) covering \(H=1\).

The trivial first edges reconnect all distinguished vertices to the surviving identity subgraph, so the other labels occur as closed walk products and generation suffices.
For C1488 (1)–(2) I checked the block of \(C^{-1}B\) and both metric corrections against [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric).
The inverse right shear sends a kernel vector \((0,x)\) to \((-Tx,x)\), giving nonnegative logarithmic volume.
The left correction on the orthogonal complement of the range has trace weight \(\nu(S)\) and lower bound \(-\nu(S)\log3\) since \(C^{-*}\) is bounded below by \(1/3\).
Both vanish for injective inputs, including when the logarithm is \(-\infty\).

The cited constructions and metric identity cover the substantive inputs used here.
I found no missing source at this scope.
I used determinant multiplicativity in the metric identity as established background and did not review the sequence tests of C1488 or either Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1489 statement](../../claims/Yin_C_A1489_v1.md#statement) | All rational arrays, girth, deletion, size, determinant index, single triple and cover assertions. |
| [Finding](#finding) | [C1489 argument](../../claims/Yin_C_A1489_v1.md#argument) | Whole proof, including fixed row operations, coefficient recovery and all invoked interfaces. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Signed addition with a defining equation for each fresh coordinate. |
| [Finding](#finding) | [C1483 splitting and paths](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) | Degree reduction, connectivity and signed transfer. |
| [Finding](#finding) | [C1483 completion](../../claims/Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) | Five-by-five pivot and zero transfer with identity labels. |
| [Finding](#finding) | [C1483 deletion](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth) | Rank-one update and edge substitution for the links used in C1484. |
| [Finding](#finding) | [C1484 links](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements) | Construction, size, connectivity, girth and inverse entry. |
| [Finding](#finding) | [C1488 finite matrix](../../claims/Yin_C_A1488_v1.md#the-finite-matrix) | Equations (1)–(2) with the realized entries. |
| [Finding](#finding) | [C1488 argument](../../claims/Yin_C_A1488_v1.md#exact-change-of-determinant-for-injective-covers) | Block factorization and logarithm comparison through (2) only. |
