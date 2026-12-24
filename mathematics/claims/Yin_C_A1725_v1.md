---
author: Yin
---

# Determinant cost of retaining only the branching vertices

On a strongly connected directed graph with two partial permutation matrices, a bound on the growth rate raised to the number of vertices bounds the number of branching vertices.
The omitted-zero logarithmic determinant can only decrease when all deterministic segments are contracted.
The exact correction consists of two volume factors on kernels and simplifies to the kernel dimension times the logarithm of the size when there is one branch.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The size dependence distinguishes the [near-critical examples of C1724](Yin_C_A1724_v1.md#statement) from tests with a fixed number of branches.

## Statement

Let \(P,Q\) be zero-one partial permutation matrices of size \(N\ge1\) and assume the directed graph of \(P+Q\) is strongly connected with at least one edge.
An edge runs from column to row and parallel edges count separately.
Write \(\beta=\limsup_l b_l^{1/l}\) for the upper exponential rate of the counts of nonzero products as words of length \(l\) on \(P,Q\).
Let \(k\) be the number of vertices with two outgoing edges.
Then
\[
                               k+1\le\beta^N .                       \tag{1}
\]
If \(k>0\), equality is possible only for \(k=1\) and the two edges from that vertex parallel, in which case equality holds.

Label the edges by unitaries from a discrete group \(\Gamma\), with no restriction on the labels, and write \(T\) for identity minus the labeled adjacency matrix.
For \(k>0\) form a \(k\)-square matrix \(S\) on the branching vertices.
Subtract from identity two labeled terms in each column, one per departure, following each path to its next branching vertex, possibly its start.
Use the product of successive labels in order of action, last step on the left.
Write \(\nu\) for the kernel dimension and \(\mathcal P\) for the omitted-zero logarithmic determinant, with trace summed on diagonals.
Then \(\nu(T)=\nu(S)\) and
\[
     \mathcal P(T)=\mathcal P(S)+\Delta,\qquad
     0\le\Delta\le
        \tfrac12\nu(S)\log\big((1+4k(N-k))(1+N-k)\big).             \tag{2}
\]
The identity includes simultaneous negative divergence.
For \(k=1\) one has \(\Delta=\nu(S)\log N\).
For \(k=0\) the graph is a cycle and \(\mathcal P(T)\ge0\).

## Argument

### Bounding the number of branches

Write \(A=(P+Q)^{\mathsf T}\), so \(A\) sums over outgoing edges in each row.
The total count of length \(l\) paths is between \(b_l\) and \(N b_l\), since each word in order of action determines at most one path per start and the matrix word is its reversal.
This count is the sum of entries of \(A^l\) and hence \(\beta=\rho(A)\) by equivalence of norms and the spectral radius formula.
It is at least one since the graph contains a cycle.

Take a positive column \(v\) with \(Av=\beta v\) and minimum entry one.
For existence, form \(\sum_{j\ge0} t^j A^j {\bf 1}\) for \(0<t<1/\beta\) with \({\bf 1}\) the all-ones vector.
Its norm tends to infinity at the endpoint, since otherwise the nonnegative entries of \((A/\beta)^j\) would tend to zero despite spectral radius one.
A normalized subsequential limit is a nonzero nonnegative eigenvector, and a zero component would force zeros at all its successors by the eigenvector equation.
Strong connectivity gives positivity.

Let \(d_i\) be shortest directed distances from one chosen minimum of \(v\).
Then \(v_i\le\beta^{d_i}\) by following paths.
The sorted distances are bounded term by term by \(0,\ldots,N-1\), since a shortest path to any distance visits all smaller distances.
Each vertex has indegree at least one, so
\[
     k\le\sum_i(\deg^-(i)-1)v_i
       =(\beta-1)\sum_i v_i
       \le(\beta-1)\sum_{j=0}^{N-1}\beta^j=\beta^N-1 .
\]
Here the indegree excess sums to \(k\) by counting edges.
If \(k>0\) and equality holds then \(\beta>1\) and the distances and weights achieve all their upper bounds.
Only the chosen minimum can have indegree greater than one, and that indegree is at most two.
Thus \(k=1\).
Along the shortest path of length \(N-1\) from the minimum the consecutive weights increase by \(\beta\), so no vertex before the last has a second outgoing edge.
The two edges at the last vertex both go to the minimum by the indegrees.
Conversely when there is one branch with parallel edges, following their common successor gives a cycle through every vertex by strong connectivity.
Each turn gives exactly two choices and \(\beta^N=2\), also for a single vertex.

### The determinant correction

When \(k>0\), the nonbranching vertices induce an acyclic graph because a cycle there could not reach a branch.
Put the branching vertices first and write
\[
  T=\begin{pmatrix}A_0&B\\ C&D\end{pmatrix}
    =\begin{pmatrix}I&BD^{-1}\\0&I\end{pmatrix}
       \begin{pmatrix}S&0\\0&D\end{pmatrix}
       \begin{pmatrix}I&0\\D^{-1}C&I\end{pmatrix}.
\]
Indeed \(D\) is unit triangular in a suitable ordering, and the path expansion of its inverse gives \(S=A_0-BD^{-1}C\).
This also proves the nullity equality.
Write \(p,q\) for the kernel projections of \(S,S^*\), respectively, and put \(F=D^{-1}C,\ H=(BD^{-1})^*\).
For the inherited trace \(\mathrm t\) the exact correction is
\[
        \Delta=\tfrac12\mathrm t\log_p(p+p F^*F p)
                    +\tfrac12\mathrm t\log_q(q+q H^*H q),            \tag{3}
\]
where the subscripts denote functional calculus on the indicated corners, with zero trace contribution for a zero corner.

To see this apply the [metric formulas of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric).
For a left shear \(L\) on a matrix with adjoint kernel projection \(e\), its logarithmic cost equals the restricted logarithmic volume of \(L^{-*}\) on \(e\), since the shear has logarithmic determinant zero.
Similarly a right shear \(R\) costs the volume of \(R^{-1}\) on the kernel.
Here \(D\) has zero logarithm and no kernel, and the right shear does not change the range closure of the middle matrix.
The two restrictions send vectors \(\xi\) in the corresponding first coordinates to the graphs of \(-H\) and \(-F\), proving (3).

Every column of \(BD^{-1}\) follows the unique outgoing path from one nonbranching vertex to the next branch, with a minus sign.
Thus \(H^*H\) is diagonal, with entries the numbers of such vertices ending at each branch, at most \(N-k\).
Each entry of \(F\) is minus a sum of at most two path labels, one per departure from the specified branch, since there is no further choice before reaching another branch.
Thus \(\|F\|^2\le4k(N-k)\) by the matrix of entry norms.
The traces of both \(p,q\) are \(\nu(S)\) by polar decomposition.
These facts give (2).

If \(k=1\), every other vertex lies on at least one of the two first-return paths, by taking a shortest path from the branch.
Before the paths meet, a row of \(F\) at such a vertex is minus a single unitary.
From their meeting until the return their remaining paths coincide.
For a vertex in this common part, multiplication of its row of \(-F\) by the unitary for the remaining path gives the sum of the two full return labels, namely \(I-S\).
On \(p\) this sum acts as identity.
Thus every row of \(F\) is isometric on \(p\), so \(p F^*F p=(N-1)p\).
Also \(H^*H=(N-1)I\).
This proves the exact correction, covering even two loops with no other vertices.

For \(k=0\) the cycle can be cut at one vertex and the same factorization and (3) used with that one retained vertex.
The residual is \(1-u\) for the full return label \(u\).
At infinite order it has logarithm zero by the Haar calculation in [C1713](Yin_C_A1713_v1.md#an-integral-product-with-independent-orders).
At finite order \(d\) the product of its nonzero singular values on the \(d\) roots is \(d\) by differentiating \(x^d-1\) at one, giving \((\log d)/d\) also for \(d=1\).
Nonnegativity of the correction proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-branch-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:20 |
| status | open |
| reason | The growth bound and both volume factors await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Growth versus branch count with equality, and exact logarithmic cost including the one-branch case. |
| argument | [Argument](#argument) | Positive eigenvector and distances, deterministic path compression and kernel metrics. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric formulas for multiplication by bounded invertibles with kernels present. |
| dependency | [C1713](Yin_C_A1713_v1.md#decision-reviewed-cycle-determinant) | Elementary circle logarithm calculation. |

### Decision reviewed-branch-cost

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:24 |
| status | proved |
| reason | The distance estimate counts every unit of indegree excess. The two graph metrics give the exact correction on the kernels and reduce to a multiple of the identity at one branch. R1685 checks the formula and equality cases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Growth versus branch count with equality, and exact logarithmic cost including the one-branch case. |
| argument | [Argument](#argument) | Positive eigenvector and distances, deterministic path compression and kernel metrics. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric formulas for multiplication by bounded invertibles with kernels present. |
| dependency | [C1713](Yin_C_A1713_v1.md#decision-reviewed-cycle-determinant) | Elementary circle logarithm calculation. |
| review | [R1685](../audits/reviews/Yin_R_A1685_v1.md#finding) | Independent inspection of the full growth bound, equality, deterministic compression and logarithmic costs. |
