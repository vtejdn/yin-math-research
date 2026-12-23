---
author: Yin
---
# Which rational entries can occur at the edges of an inverse cubic biadjacency?

The three inverse columns seen at each distinguished vertex must add to a coordinate vector.
These are the only constraints over the rationals, even with arbitrarily large prescribed girth.
For fixed numbers of distinguished vertices and fixed minimum girth the smallest graph has size comparable to the logarithm of the height of the desired rational entries.

I developed this construction for Yin on 23 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It answers the realization question for [the matrix in C1488 (1)](Yin_C_A1488_v1.md#the-finite-matrix) by retaining all the distinguished columns throughout a signed linear computation.

## Statement

Let \(k\ge1\) and let \(W=(w_{a,b,l})\) be a rational matrix with \(k\) rows and \(3k\) columns indexed by \(1\le b\le k,\ 1\le l\le3\).
For a simple connected cubic bipartite graph with invertible biadjacency \(C\) of side size \(N\), choose distinct columns \(j_b\) and number the rows incident to column \(j_b\) as \(i_{b,1},i_{b,2},i_{b,3}\).
We ask for
\[
           w_{a,b,l}=(C^{-1})_{j_a,i_{b,l}} .                     \tag{1}
\]
There is such a graph if and only if
\[
                      \sum_{l=1}^3 w_{a,b,l}=\delta_{ab}.          \tag{2}
\]
When (2) holds the \(3k\) incident rows can be taken pairwise distinct and the graph remaining after removal of all \(k\) chosen column vertices can be taken connected.

Let \(d\) be the least positive common denominator of \(W\), and set
\[
   H=\max\{d,\max_{a,b,l}|d w_{a,b,l}|\},\qquad
   L=k+\sum_{a,b,l}\log(1+|d w_{a,b,l}|).
\]
For every integer \(g\ge4\) there is such a graph with girth at least \(g\) and
\[
                       N\le e^{A g} L                              \tag{3}
\]
for an absolute constant \(A\).
In every realization \(H\le 3^N\).
More generally, put \(\Lambda=W\mathbb Z^{3k}\subset\mathbb Q^k\), containing \(\mathbb Z^k\) by (2).
Then
\[
                      [\Lambda:\mathbb Z^k]\mid |\det C| .         \tag{4}
\]
For fixed \(g,k\) the minimum \(N\) is therefore of order \(\log(2+H)\), with constants depending on \(g,k\).
In particular for \(k=1\) **every** rational triple summing to one occurs as the three entries of a row of \(C^{-1}\) at the edges incident to that vertex.

If on such a constructed graph we label the indicated edges by \(g_{b,l}\) in a group and keep every other label trivial, the cover is connected whenever \(g_{b,1}=1\) for every \(b\) and the other labels generate the group.
The matrix and logarithm formulas of [C1488 (1)–(2)](Yin_C_A1488_v1.md#the-finite-matrix) then apply with the prescribed \(W\).

## Argument

### Necessary conditions

Equation (2) is the corresponding block of \(C^{-1}C=I\).
The entries in (1) are ratios of cofactors to \(\det C\), so \(d\) divides \(|\det C|\).
As \(\|C\|\le3\), the absolute determinant and every absolute cofactor are at most \(3^N\), giving the bound on \(H\).

The lattice \(C^{-1}\mathbb Z^N\) contains \(\mathbb Z^N\) with index \(|\det C|\), by applying \(C\) and using the integer determinant index formula.
Projecting to the distinguished coordinates induces a surjection on the corresponding quotients modulo integer vectors onto the projected lattice modulo \(\mathbb Z^k\).
This latter quotient contains \(\Lambda/\mathbb Z^k\) by (1).
The order of a subgroup of a finite quotient divides the order of the original finite group, proving (4).

### A computation keeping the input degrees equal to three

Introduce formal commuting variables \(z_{b,l}\) and use input coordinates \(x_b\) and auxiliary coordinates \(y_{b,l}\).
Start with the three defining equations per input
\[
                         z_{b,l} x_b-y_{b,l}=0 .
\]
These are the only occurrences of \(x_b\).
Impose the remaining \(k\) equations
\[
                         \sum_{b,l} d w_{a,b,l}\,y_{b,l}=0 .
\]
Use fresh coordinates for the intermediate sums in binary computation of each nonzero integer multiple, using doubling and addition of the original coordinate according to its digits.
Treat signs in the final sums and form them by binary additions, as in the [sparse construction of C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension).
Each new coordinate comes with one defining equation with a signed identity pivot.
The final equation in each row sets its computed sum to zero.
The number of coordinates, equations and signed occurrences is \(O(L)\), since a nonzero integer of modulus \(q\) costs \(O(\log(1+q))\) terms.
There are just as many equations as coordinates.
Eliminating the auxiliary coordinates without disturbing \(x\) gives the \(k\)-square matrix
\[
                   M(z)_{ab}=d\sum_l w_{a,b,l}z_{b,l},
                       \qquad M(\mathbf1)=d I_k.                  \tag{5}
\]

Before splitting any degrees add the pair \(+1,-1\) at one fixed auxiliary column in every row, and in a fixed row at every auxiliary column.
The number of occurrences is still \(O(L)\).
Ignoring signs, the graph after removal of all \(x\) columns is connected and spanning on the remaining vertices.
Apply [the row and column splittings of C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths).
Each row split lowers the total row excess above degree three by one, keeps old column degrees and adds a column of degree two.
The corresponding column step has the transposed properties.
The total size is still \(O(L)\), even if the added pairs had created large individual degrees.
The distinguished columns \(x_b\) have exactly three occurrences, so they are never split.
Splitting a vertex connects its two parts through a fresh vertex without using any distinguished column.
Thus connectivity after removal is preserved.

Replace signed edges by the paths of C1483, keeping each formal variable on the attachment at its distinguished column.
After removal of those columns, the new part of each incident path remains attached to its old row.
Use the [five-by-five degree completion](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) with all added labels equal to one, necessarily attaching at undistinguished vertices.
The resulting cubic multigraph has size \(O(L)\).
Replace all edges by the [links of C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements), again leaving the formal variable on the attachment at the distinguished column.
All other entries are ordinary ones at edges.
The new graph is simple of girth at least \(g\), and (3) follows from the exponential bound on the link size.
The incident rows are distinct because every former edge has its own link.
Deleting all distinguished columns leaves each of their links attached to the rest of the graph by the old row.
All other links remain connected across their ends.
This proves the required connectivity and hence the cover assertion, since the first trivial edge reconnects each distinguished vertex by identities and the remaining labels are then realized by closed walks.

### Reading the entries without changing coordinates

Write \(C(z)\) for the final matrix, \(C=C(\mathbf1)\) and \(J\) for the ordered list of distinguished columns.
Only columns in \(J\) involve \(z\).
The \(N-k\) auxiliary coordinates can be eliminated by fixed row operations independent of \(z\), with no change of the \(x\) variables.
Indeed the last link pivots give a common factor \(-1/2\), which we divide out, and degree completion has zero transfer.
Path pivots, inverse splittings and the defining equations eliminate in reverse construction order.
Every coefficient of every eliminated column is constant.
When undoing a column split, the duplicated variable is auxiliary, so its two-term defining relation also uses only ordinary coefficients.
This leaves the original equations (5), since the canceling pairs sum to zero.
Thus, ordering distinguished columns first, an invertible constant row transformation gives
\[
                    \begin{pmatrix}M(z)&0\\ F(z)&I_{N-k}\end{pmatrix}
\]
for some \(F(z)\).
In particular \(C\) is invertible.
Using the same transformation at \(\mathbf1\) and \(z\), the \(J,J\) block of \(C^{-1}C(z)\) equals \(M(\mathbf1)^{-1}M(z)\).
In position \(a,b\), the coefficient of \(z_{b,l}\) on the first side is \((C^{-1})_{j_a,i_{b,l}}\), while (5) gives \(w_{a,b,l}\) on the other side.
This proves (1).

Finally \(L\le k+3k^2\log(1+H)\), and \(N\ge1\) together with \(H\le3^N\) proves the size comparison.

## Current assessment

[Selected decision](#decision-reviewed-inverse-realization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:01 |
| status | open |
| reason | Realization for arbitrary signs and rational entries, the preservation of the distinguished variables, the determinant index and size estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessity and sufficiency of the column triple sums for a rational inverse submatrix, with large girth, connectivity after deletion, optimal fixed-parameter size order and the lattice index obstruction on determinant. |
| argument | [Argument](#argument) | Keep three formal occurrences of each input, compute the prescribed integer multiples by binary additions, connect only through the other columns and recover all coefficients from a fixed row transformation. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Degree reduction, signed paths and completion by the five-by-five block. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Quantitative links and their inverse transfer. |
| dependency | [C1488](Yin_C_A1488_v1.md#decision-initial) | Formula (1) and the finite matrix comparison (2) for the cover consequence only. |
| support | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Defining equations for a sum with fresh auxiliary variables. |

### Decision reviewed-inverse-realization

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:08 |
| status | proved |
| reason | I accept the proof on the fresh independent inspection in R1448. The fixed auxiliary columns give one row transformation for all the formal entries, including zero and negative prescribed values. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessity and sufficiency of the column triple sums for a rational inverse submatrix, with large girth, connectivity after deletion, optimal fixed-parameter size order and the lattice index obstruction on determinant. |
| argument | [Argument](#argument) | Keep three formal occurrences of each input, compute the prescribed integer multiples by binary additions, connect only through the other columns and recover all coefficients from a fixed row transformation. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Degree reduction, signed paths and completion by the five-by-five block. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Quantitative links and their inverse transfer. |
| dependency | [C1488](Yin_C_A1488_v1.md#decision-reviewed-fixed-inverse) | Formula (1) and the finite matrix comparison (2) for the cover consequence only. |
| support | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Defining equations for a sum with fresh auxiliary variables. |
| review | [R1446](../audits/reviews/Yin_R_A1446_v1.md#finding) | Initial inspection with incidental display of later adoption metadata on the prerequisite C1488. The adoption below relies on the fresh inspection. |
| review | [R1448](../audits/reviews/Yin_R_A1448_v1.md#finding) | Fresh independent inspection of all assertions, including the inverse entry calculation, lattice index, connectivity, sizes and the finite formulas of C1488. |
