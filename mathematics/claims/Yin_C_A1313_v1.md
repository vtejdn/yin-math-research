---
author: Yin
---

# Comparing a graph of groups to any realization faithful on the vertices

A homomorphism of a graph group may identify many distinct paths while preserving the trace at each vertex.
In that case rank cannot increase.
If it stays the same, the omitted-zero logarithm of the original matrix has a lower bound from its image, with an explicit cost per edge traversal.
This applies also when both matrices have kernels.
For a family of maps separating finite sets, only one target at a time has to give a finite logarithmic integral, provided the target ranks have a common denominator.

I developed these comparisons for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1292](Yin_C_A1292_v1.md#two-realizations) with the identity on the shared inputs, and the [elimination of the chain in C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal).
There is no sign hypothesis and no restriction on the edge groups.

## Statement

Let \(G\) be the fundamental group of a connected graph of discrete groups with injective edge maps.
Allow loops and infinite graphs.
Use left convolution, regular ranks, the sum of group traces on matrix diagonals, and \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel.
A matrix \(B\) over \(\mathbb C G\) can be written using based loops as
\[
             B=B_0+\sum_\alpha A_\alpha w_\alpha,\qquad
                   b=\sum_\alpha s_\alpha\operatorname{rank}_{\mathbb C} A_\alpha .
\]
Here \(B_0\) is over the base vertex group, \(A_\alpha\) are ordinary complex coefficient matrices, and \(w_\alpha\) are loops with \(s_\alpha\) edge traversals, with arbitrary vertex elements along the path.
Fix any such finite expression, counting tree edges too.
Use the same spanning tree convention as in [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs).

For any homomorphism \(\rho:G\to P\) into a discrete group injective on each vertex,
\[
   \operatorname{rk}_G B\ge\operatorname{rk}_P\rho B,\qquad
   \operatorname{rk}_G B=\operatorname{rk}_P\rho B
        \ \Longrightarrow\
       \boxed{\mathcal P_G(B)\ge\mathcal P_P(\rho B)-b\log 2.}        \tag{1}
\]
The cost is attained for the identity vertex with one loop of trivial edge group, taking \(B=1+t\) on the resulting infinite cyclic group and \(\rho t=1\).

Suppose such maps \(\rho_i:G\to P_i\) separate each finite subset eventually, allowing a directed net.
Then the image ranks converge to the original ranks for all fixed complex matrices.
For a subfield \(k\subseteq\mathbb C\), if all finite matrices over the \(kP_i\) have ranks in \(d^{-1}\mathbb Z\) with one fixed integer \(d\ge1\), then each fixed matrix over \(kG\) has **eventually equal** image ranks and the same denominator bound on \(G\).
If in addition all such target matrices have finite \(\mathcal P\), so do the matrices over \(kG\).
No uniform lower bound in \(i\) is needed.

In particular fix vertex groups, and on every edge a group with two fixed embeddings.
Use at each stage subgroups of those edge groups with the restricted embeddings.
If these decrease along the directed set, the group for the intersections maps to the stage groups with the above convergence.
Thus a common rank denominator and determinant class pass to the graph on the intersections.
There is no finite-index requirement in this passage.

## Argument

### Retaining the two individual algebras

Use [the incidence placement of C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) for any finite list of private and incidence inputs.
The vertex algebra is a sum of full matrix blocks over the respective vertex von Neumann algebras.
The edge algebra consists of one full block per edge over its own group algebra completed in the regular representation, transported to the two incidence blocks by the crossing unitary, together with the private scalar blocks.
Their common base \(\mathcal B\) has just the separate incidence blocks over the edge groups and the private scalar blocks.
The two algebras are free over this base.
As noted in [C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra), the reduced path proof only uses the two inclusions and the vanishing vertex expectation on a reduced return.

In matrices over \(\mathcal N(P)\) the two algebras separately have trace-preserving normal copies by using \(\rho\) on their entries and crossings.
Indeed it is injective on the vertices, hence also the edges, and each individual group inclusion preserves the trace by the [coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The transport on a full edge block is unitary conjugation by a diagonal block matrix.
The relations in \(G\) ensure agreement on the base.
This does not require the two images to be free or an extension of \(\rho\) to the whole von Neumann algebra of \(G\).

For a stack \(Z\) of vertex rows and edge rows in this placement, assume that the edge rows use only the incidence inputs and that the respective Grams are in their indicated algebras.
For the image stack write \(\rho Z\) with the same placement.
Let \(n_0\) be the number of incidence inputs.
Use [C1292 (1)–(2)](Yin_C_A1292_v1.md#two-realizations) with \(e\) the projection onto all incidence inputs and \(F=e\).
The second Gram is supported on \(e\), which is central in \(\mathcal B\).
Taking the change \(e\) leaves the second block of rows unchanged, so
\[
           \nu_G(Z)\le\nu_P(\rho Z),\qquad
           \mathcal P_G(Z)\ge\mathcal P_P(\rho Z)
                                     -(n_0/2)\log 2                 \tag{2}
\]
where \(\nu\) is kernel dimension and the second assertion requires equality in the first.
We use (2) only with group-ring rows, so all individual images are specified.

### Counting the shared inputs

Pad by zero rows or columns to a common square size.
This changes neither the ranks nor the positive singular values in \(G\) or \(P\).
Take the [selfadjoint chain and path equations of C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal) of length \(h\) on this matrix.
We recall precisely what is needed.
With \(Y=\left(\begin{smallmatrix}0&B\\ B^*&0\end{smallmatrix}\right)\), use \(I_h\otimes Y-J_h\otimes I\), where \(J_h\) has ones just above the diagonal.
Its nullity is \(\nu(Y)\), twice the nullity of the padded matrix, and its omitted-zero integral is \(2h\mathcal P(B)\).
The shift on the kernel of \(Y\) has only ones among its positive singular values and the complementary block uses the [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).

For a path \(g_0 u_{e_1}g_1\cdots u_{e_s}g_s\) factor the coefficient matrix as \(D C\) through its ordinary rank, now over the complex numbers.
Use \(y_s=g_s C x\), \(z_j=u_{e_j}y_j\) and \(y_j=g_j z_{j+1}\) for \(j<s\), using all \(s\) crossing equations.
Insert \(Dg_0 z_1\) into the original output.
The crossing rows are the edge rows, with the reverse crossing put into the forward placement by multiplying its row by the forward unitary.
The others give the vertex rows.
Taking the reversed paths with adjoint coefficients for the lower block gives \(n_0=4hb\).
All zero-length terms and the shift remain at the base vertex.
This only uses a rank factorization, so the passage from the integral coefficients in C1287 introduces no new condition.

In both groups the auxiliary pivot is unit triangular in evaluation order and the Schur complement is the indicated chain.
The crossing row convention preserves the Gram.
Thus the first inequality of (2) gives the rank inequality in (1).
If the ranks agree, the second comparison in (2) applies for every \(h\).
In both groups, elimination changes the logarithm by at most a constant independent of \(h\), exactly as in [C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal).
Indeed the two shears have logarithm zero by the triangular formula and norms and inverse norms bounded independently of \(h\) because the pivot and off-diagonal blocks are direct repetitions.
Apply [C726 (4)](Yin_C_A0726_v1.md#changes-of-metric) at the common nullity, independent of \(h\).
This gives inequalities in both directions also for \(-\infty\).
Hence when the right side is finite,
\[
                 2h\mathcal P_G(B)\ge2h\mathcal P_P(\rho B)
                                            -2hb\log 2-O(1).
\]
Divide by \(2h\) and pass to infinity.
An infinite negative right side in (1) is automatic.

In the cyclic example \(b=1\) and the image has logarithm \(\log 2\).
The original logarithm is the circle average of \(\log|1+z|\), equal to zero.
Indeed the logarithmic singularity is integrable, the average for \(1-z\) is the same, and adding the two averages gives the average for \(1-z^2\), unchanged from \(1-z\).
Both ranks are one.

### Passage to an intersection

If the maps separate finite subsets eventually, all fixed trace moments of the positive Gram matrices agree eventually, one moment at a time.
Each depends only on finitely many group elements and their equality to the identity.
There is a common norm bound by the coefficient sums.
Thus the spectral measures converge weakly by polynomial approximation, and the upper limit of the masses at zero is at most the mass at zero in the source.
Together with the first inequality of (1) this proves convergence of the ranks.
The common lattice gives eventual equality and the second inequality of (1) now only needs one sufficiently late target for each fixed test.

For the assertion about edge groups, use the same spanning tree and the maps equal to the identity on the vertex labels and preserving the crossing symbols.
They are homomorphisms since the relations in the source hold at every stage.
The maps are injective on the vertices.
By [graph normal form](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability), any reduced nonempty closed path with edge traversals in the source remains reduced eventually.
Each forbidden pinch only requires that one fixed vertex element remain outside an incidence image, and these images decrease to the indicated intersection by injectivity of the larger edge maps.
No condition is needed for a nonidentity element in a single vertex.
Thus each nonidentity element stays nonidentity eventually.
Apply this to pairwise differences on a finite set and use the preceding comparison.
All path arguments concern finitely many edges and vertices at a time, using [the based loop convention](Yin_C_A0839_v1.md#a-loop-and-a-graph).

Rank stabilization here requires only the given common rank denominator on the approximating graphs, and makes no assertion about uniformity of the stage at which a rank is reached.
For determinant class we use finiteness of the logarithm on a sufficiently late image of each test.

## Current assessment

[Selected decision](#decision-reviewed-vertex-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:21 |
| status | open |
| reason | The comparison with a vertex-injective image and the limit transfer await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds in (1), sharpness, convergence, the common denominator and passage to intersections. |
| argument | [Argument](#argument) | The two realizations, identity change, chain, trace moments and reduced paths. |
| dependency | [C1292](Yin_C_A1292_v1.md#two-realizations) | Equations (1)–(2) for the free sum and the unchanged stack in the image. |
| dependency | [C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | Applicability of the incidence construction to arbitrary edge groups. |
| dependency | [C1287 incidence](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Individual matrix algebras and freeness over the base by reduced paths. |
| dependency | [C1287 chain](Yin_C_A1287_v1.md#two-inputs-per-traversal) | Elimination for arbitrary chain lengths and two incidence inputs per crossing. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithms used off the kernel and for the shears. |
| dependency | [C726](Yin_C_A0726_v1.md#changes-of-metric) | Equation (4) for changes of the omitted-zero logarithm at fixed nullity. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace-preserving inclusions on each vertex and edge. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form and reduction on the finite subgraphs involved. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Based path interpretation in the underlying graph, also for infinite graphs. |

### Decision reviewed-vertex-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:27 |
| status | proved |
| reason | Both incidence algebras are preserved individually. The identity change gives the rank inequality and the chain removes the kernel cost at equal rank. Separation then gives eventual equality in a fixed rank lattice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds in (1), sharpness, convergence, the common denominator and passage to intersections. |
| argument | [Argument](#argument) | The two realizations, identity change, chain, trace moments and reduced paths. |
| dependency | [C1292](Yin_C_A1292_v1.md#two-realizations) | Equations (1)–(2) for the free sum and the unchanged stack in the image. |
| dependency | [C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | Applicability of the incidence construction to arbitrary edge groups. |
| dependency | [C1287 incidence](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Individual matrix algebras and freeness over the base by reduced paths. |
| dependency | [C1287 chain](Yin_C_A1287_v1.md#two-inputs-per-traversal) | Elimination for arbitrary chain lengths and two incidence inputs per crossing. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithms used off the kernel and for the shears. |
| dependency | [C726](Yin_C_A0726_v1.md#changes-of-metric) | Equation (4) for changes of the omitted-zero logarithm at fixed nullity. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace-preserving inclusions on each vertex and edge. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form and reduction on the finite subgraphs involved. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Based path interpretation in the underlying graph, also for infinite graphs. |
| review | [R1266](../audits/reviews/Yin_R_A1266_v1.md#finding) | Independent review of both comparisons, sharpness and all limiting uses, including the clarification of the required target finiteness. |
