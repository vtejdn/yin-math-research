---
author: Yin
---

# The gap between unequal side lengths at spectral equality

For [A0002](../tasks/Yin_T_A0002_v2.md#contract) take a multiplication table in which each product occurs twice.
The two mate walks in [C795](Yin_C_A0795_v1.md#statement) must satisfy \(\mu_A+\mu_B\ge0\) in the infinite amenable case.
Here we restrict how close unequal side lengths can be when both centered upper eigenvalues are zero.
The calculation uses the Gram matrix of the **walk**, with one vector per part of a multipartite graph.
These vectors are separate from the directions of [C801](Yin_C_A0801_v1.md#statement).

## Statement

Let \(m<n\) and let the mates be an involutive pairing of an \(m\)-by-\(n\) rectangle such that mates always differ in both coordinates.
Let \(R_A(i,h)\) be the fraction of cells of row \(i\) paired with cells of row \(h\), and \(R_B\) the corresponding column matrix.
Assume the largest eigenvalue of each of these two symmetric stochastic matrices on the respective centered subspace is zero.
In particular this applies by [C795, (4)](Yin_C_A0795_v1.md#statement) to a normalized inclusion-minimal complex zero product on a torsion-free amenable group with pair fibers and \(\mu_A+\mu_B=0\).
Reverse the table if needed to put the smaller side first.

Put \(t=n-m\).
Then
\[
              m=(k-1)t,\qquad n=kt,\qquad
                t\ge2,\quad 2\le k\le8,\qquad n/m\ge 8/7 .                       \tag{1}
\]
The column graph has \(k\) parts of size \(t\), with no edges inside a part and every cross pair occurring once.
The row graph is complete multipartite with constant multiplicities on each pair of parts.

When \(k\ge4\), all nonzero row multiplicities are one or two.
On the set of **row parts** let \(D\) be the simple graph joining parts with multiplicity two.
Let \(w_i\) be the size of part \(i\).
The following restrictions hold up to relabeling.

* For \(k=8\), \(D\) is a path on three vertices with sizes \(2t,3t,2t\) in order.
* For \(k=7\) the possibilities are
  \[
  \begin{array}{c|l}
  D & \text{sizes along the path or cycle}\\ \hline
  P_4 & t,2t,2t,t\\
  P_5 & x,x+t,2t,2t-x,t-x\quad(0<x<t)\\
  C_6 & x,y,y+t-x,2t-x,2t-y,x+t-y .
  \end{array}                                                                   \tag{2}
  \]
  All sizes must be positive integers.
* For \(k=6\), either \(D\) is a five-cycle with all sizes \(t\), or \(D\) has a vertex of degree three.
  In the latter case there are at most ten parts, the maximum degree is three and every nonneighbor distinct from a given degree-three vertex has exactly one common neighbor with it.

If **every pair of distinct rows occurs**, so every \(w_i=1\), there are the additional bounds
\[
   k\le6,\qquad
   \begin{array}{c|c|l}
       k&t& \text{further restrictions}\\ \hline
       6&2&D\text{ is the Petersen graph}\\
       5&2,3,4&\text{at }t=4\text{ every nonadjacent pair has two common neighbors}\\
       4&2\le t\le9&\text{at }t=9\text{ adjacent pairs have one common neighbor and nonadjacent pairs five}.
   \end{array}                                                                   \tag{3}
\]
The entries list necessary possibilities without asserting realizability of a pairing or a group.
There is no additional upper bound on \(t\) here for \(k=2,3\).

## Argument

### Multiplicities and the graph of the double edges

For a walk \(R\) on \(s\) labels use the matrix \(\mathbf 1\mathbf 1^{\mathsf T}-s R\).
It kills constants and is positive semidefinite on their orthogonal complement by hypothesis.
The diagonal is one.
Its unit Gram vectors coincide precisely for nonadjacent labels, including equality.
This gives the partitions into parts and the constancy of the multiplicities between parts.
On columns every entry of \(m R_B\) is an integer at most \(2m/n<2\).
Each column thus has \(m\) distinct neighbors and its part has size \(t\).
If \(t=1\), the column walk has strictly negative centered spectrum.
This proves the elementary part of (1), as in [C795](Yin_C_A0795_v1.md#the-graphs-at-equality).

Suppose \(k\ge4\).
The entries of \(nR_A\) are integers at most \(2n/m=2k/(k-1)<3\).
Choose one unit Gram vector \(z_i\) per row part.
For distinct parts,
\[
            \langle z_i,z_j\rangle=
             \begin{cases}
               -(k-2)/k,& i\sim_D j,\\
               1/k,& i\not\sim_D j.
             \end{cases}                                                       \tag{4}
\]
In particular, writing \(D\) also for the adjacency matrix, we have
\[
       Dw=w+t\mathbf 1,\qquad
       (\langle z_i,z_j\rangle)_{ij}
         = k^{-1}\mathbf 1\mathbf 1^{\mathsf T}+(k-1)k^{-1}(I-D).               \tag{5}
\]
The first equation counts all cells of a fixed row in part \(i\).
They cover the \(m-w_i\) rows outside the part and visit each row in the neighboring parts of \(D\) one extra time.

Hence \(D\) is connected.
If there were two components, on each the restriction of \(w\) would have strictly positive quadratic form for \(D-I\).
A nonzero linear combination of those two restrictions summing to zero contradicts (5).
Moreover at least one vertex has degree at least two, since one isolated vertex or a single edge cannot satisfy the first equation of (5).

### Small degrees and the extreme ratios

Let a vertex have degree \(d\) and put \(z=\sum_{j\sim_D i}z_j\).
From (4) and Cauchy–Schwarz,
\[
        d^2(k-2)^2/k^2
             =\langle z_i,z\rangle^2
             \le\|z\|^2\le d+d(d-1)/k.
\]
Thus
\[
                                d(k-4)\le k .                                  \tag{6}
\]
Taking \(d\ge2\) gives \(k\le8\) and proves (1).
If \(k\ge5\), there are no triangles, since the squared norm of the sum of three pairwise adjacent vectors would be \(3-6(k-2)/k<0\).

For \(k\ge7\) the connected graph has maximum degree two.
For \(k=6\) the same reasoning below applies if its maximum degree is two.
For a cycle the sum of \(Dw=w+t\mathbf1\) gives the length \(k-1\).
A cycle of length \(l\ge7\) is impossible by (5), using the centered eigenvector \((\cos(2\pi j/l))_{j=1}^l\) with eigenvalue \(2\cos(2\pi/l)>1\).
For a path on \(l\ge6\) vertices use the centered vector \((\sin(2\pi j/(l+1)))_{j=1}^l\), with eigenvalue \(2\cos(2\pi/(l+1))>1\).
Both formulas follow by adding the entries at adjacent positions, with zero end values outside the path.

For a path on three to five vertices, use \(w_0=w_{l+1}=0\) and the recurrence
\[
                       w_{j+1}=w_j+t-w_{j-1}.
\]
Starting at \(w_1=x\) gives successive terms \(x+t,2t,2t-x,t-x,0\).
Thus the three possible lengths give respectively the stated path at \(k=8\) and the two paths in (2), with \(k\) determined by the sum of sizes.
For cycles, starting at \(x,y\) gives the six terms in (2) and then repeats.
Period five forces every term equal to \(t\).
This proves the path and cycle assertions.

For \(k=6\) a vertex of degree three attains equality in (6).
Consequently the three neighbor vectors sum to \(-2z_i\).
Taking the inner product with the vector of a nonneighbor distinct from \(i\), if it has \(c\) neighbors among the three, gives \((3-5c)/6=-2/6\), so \(c=1\).
There are at most \(1+3+3\cdot2=10\) parts.

### Complete row graph

Here \(w=\mathbf 1\) and \(D\) is regular of degree \(t+1\ge3\) whenever \(k\ge4\).
By (6), \(k\le6\).
At \(k=6\) one has \(t=2\) and ten vertices.
Around any vertex the three neighbors are independent and the remaining six vertices each see one of them.
Each of these six vertices has degree two within the six, so they form a six-cycle by the triangle exclusion.
The two children of any one first neighbor cannot be adjacent, and cannot be at distance two on the cycle since then they would have two common neighbors.
They must be opposite.
This is the Petersen graph.
For instance in the model of disjoint two-element subsets of \(\{1,\ldots,5\}\), start at \(\{1,2\}\) with its three neighbors inside \(\{3,4,5\}\).
The other six pairs are \(\{a,b\}\) with \(a\in\{1,2\}\), \(b\in\{3,4,5\}\), adjacent when both choices differ, with opposite pairs having the same \(b\).

At \(k=5\), (6) gives \(t\le4\).
If \(t=4\), equality forces the five neighbor vectors to sum to \(-3z_i\).
For each nonneighbor the same inner product calculation gives \((5-4c)/5=-3/5\), so \(c=2\).

It remains to check \(k=4\).
By (4) the vectors on a triangle sum to zero.
Thus every adjacent pair has at most one common neighbor, since the third vector would be uniquely specified and distinct parts have distinct vectors.
The common neighbors of a nonadjacent pair are independent, as an edge among them would have both endpoints of the original pair as common neighbors.
If there are \(c\) common neighbors, take the inner product of the sum of their vectors with the sum of the original two vectors.
By (4) and Cauchy–Schwarz,
\[
                             c^2\le \frac52\,\frac{c(c+3)}4 ,
\]
so \(c\le5\).
From a fixed vertex there are \((t+1)t\) walks of length two which do not return immediately.
At most \(t+1\) of them end at neighbors and at most \(5(2t-2)\) at the other vertices.
Thus \((t+1)(t-1)\le10(t-1)\).
This gives \(t\le9\) and forces both common neighbor bounds to be equalities at every vertex for \(t=9\).
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-unequal-sides)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:31 |
| status | open |
| reason | The restriction on the two side lengths and the small graphs at the boundary await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The unequal size gap, paths and cycles, degree and codegree restrictions, complete row case and application to spectral equality. |
| argument | [Argument](#argument) | The two walk matrices, (4)–(6), connectivity, small graph calculations and the bounds in (3). |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Part 3 for the implication from spectral equality on an inclusion-minimal complex zero product to the two centered eigenvalue hypotheses. |

### Decision reviewed-unequal-sides

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:36 |
| status | proved |
| reason | The Gram matrix on the row parts limits degrees in the double graph, which gives the ratio bound. The weighted path and cycle equations and the common neighbor counts give the listed boundary cases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The unequal size gap, paths and cycles, degree and codegree restrictions, complete row case and application to spectral equality. |
| argument | [Argument](#argument) | The two walk matrices, (4)–(6), connectivity, small graph calculations and the bounds in (3). |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Part 3 for the implication from spectral equality on an inclusion-minimal complex zero product to the two centered eigenvalue hypotheses. |
| support | [BH12](../audits/literature/BH12/readme.md#yin) | Attribution of the path and cycle spectra and uniqueness of the graph with parameters \((10,3,0,1)\), both checked directly here. |
| review | [R771](../audits/reviews/Yin_R_A0771_v1.md#finding) | The whole statement and proof, the spectral equality hypotheses in C795 and the attribution of the two elementary graph calculations. |
