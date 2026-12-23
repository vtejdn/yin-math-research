---
author: Yin
---

# Passing determinant class through a graph by agreement of logarithmic filtrations

We give a sufficient condition for determinant class on a fundamental group of a graph of groups.
It is tested separately at each end of each edge.
The two tests there need no common overgroup of the vertices and no determinant sign.
A version with moving coefficients will also permit uniform lower bounds.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The [first version](Yin_C_A1345_v1.md#a-sequence-of-graphs) left the ring requirement ambiguous for ordinary group labels in the moving assertion.
Here it applies to every such label, as needed in the proof.
The argument uses [C1344](Yin_C_A1344_v1.md#statement) for the actual logarithmic volumes, replacing the heights in the [graph calculation of C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs).

## Statement

### A single graph

Write \(M_J=\mathcal N(J)\) for the group von Neumann algebra of a discrete group \(J\) in its left regular representation, \(U_J=L^0(M_J)\) and \(R_J\) for the actual \(*\)-regular closure of \(kJ\) in \(U_J\), with a fixed conjugation-stable subfield \(k\subseteq\mathbb C\).
Use the group trace and its sum \(\mathrm t\) on matrix diagonals.
Let \(\mathcal P\) be the integral of the logarithm on the positive singular values omitting the kernel, and \(\mathrm{DC}_k(J)\) its finiteness for every finite matrix over \(kJ\).
Use arbitrary connected graphs of discrete groups with injective edge maps.

For \(H\le J\), suppose \(J\) has \(\mathrm{DC}_k(J)\) and a common denominator for all finite matrix ranks over \(kJ\).
Say that the **logarithmic filtrations agree** for \(H\le J\) if the following holds for every number of inputs and every sequence of bounded positive invertible metrics \(C_j\) over \(M_H\) with a common upper bound.
They need no common lower bound.
Use [C1344 (1)](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) for any nonprincipal ultrafilter on the positive integers modulo the bounded elements.
At every parameter the largest maximizers for the two lattices of fixed subspaces over \(R_H\) and over \(R_J\) must coincide.

If every vertex satisfies the two stated vertex hypotheses and the logarithmic filtrations agree at every incidence, the graph group \(G\) satisfies \(\mathrm{DC}_k(G)\).
There is no need for one common denominator across the vertices.
For \(k=\mathbb C\), agreement of logarithmic filtrations implies [agreement of the rank filtrations of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).
In particular its graph conclusions apply under these same assumptions.

### A sequence of graphs

Use \(\omega,\Lambda,L\) and brackets as in [C1344](Yin_C_A1344_v1.md#ordered-volumes).
Require \(L\) proper.
Allow a graph \(G_j\) at each site, writing the same symbol for its fundamental group.
Fix finitely many based loop forms, with fixed incidences and orders of traversal, including loops of length zero.
The groups, embeddings, crossings and intervening vertex labels may change.
The labels immediately before and after each crossing are in the corresponding vertex groups.

For each used vertex or edge \(J=(J_j)\), take a unital \(*\)-subring \(\mathscr R_J\) of sequences in the \(U_{J_j}\) modulo equality on a set in \(\omega\).
Require closure under coordinatewise matrix relative inverses and inclusion of the edge rings in the adjacent vertex rings under the incidence maps.
Assume the following on the vertex rings, hence also the edge rings.

1. In each size the sequences of projections over \(\mathscr R_J\) have a finite list of possible dimensions, each taking one rational value on a set in \(\omega\) as in C1344.
2. For every fixed-size matrix over \(\mathscr R_J\) represented by bounded operators \(T_j\) at the individual sites, \(\mathcal P(T_j)\) is finite on a set in \(\omega\) and \([\mathcal P(T_j)]=0\).

These conditions give the lattices of C1344 using the projections over \(\mathscr R_J\).
For each used incidence and each sequence of metrics over the edge with \(s_j I\le C_j\le M_j I\) as in C1344, require equality of the largest maximizers over the edge and over the incident vertex in every size and at every parameter.

Let \(B_j\) be a matrix of fixed shape written as a fixed sum of the indicated loop forms with scalar coefficient matrices, or more generally with intervening bounded vertex entries in the specified rings.
In **both** cases require that every intervening vertex entry, including every initial, final or length-zero entry and every sequence of group labels, belongs to its specified vertex ring.
Place all scalar coefficients at the base vertex and include them in its ring.
Assume that for every such vertex entry \(a_j\) in the expression one has \([\log^+\|a_j\|]=0\), taking \(\log^+0=0\).
Then
\[
           \mathcal P_{G_j}(B_j)>-\infty\quad\text{on a set in }\omega,
            \qquad [\mathcal P_{G_j}(B_j)]=0 .                       \tag{1}
\]
The shape and the number of terms are fixed before passing to the sequence.
The assertion does not bound the loss for arbitrarily long paths at once.

## Argument

### Subordination on a fixed list of inputs

By [the subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) the edge rings inherit the trace statements.
If a matrix over such a ring is bounded in a vertex at a site then it is bounded with the same norm in the smaller group by faithfulness of the spectral calculus.
All kernels, range projections, meets and joins are available by matrix relative inversion.
One can represent projections by actual projections, changing representatives on an exceptional set.
The addition map on two subspaces has the positive singular values of the row of their two projections, so C1344 applies.

Suppress \(j\) in each calculation at one site.
Use [the incidence placement of C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) on \(n\) inputs.
There are private inputs at the vertices and separate inputs for each used incidence, distinguishing the ends of a loop.
Take two blocks of rows on these inputs.

* \(X_1\) consists of separate vertex matrices over the given vertex rings.
* \(X_2\) is zero on private inputs.
  For each edge \(e:v\to w\), its rows on the pair of incidence blocks are a matrix over the given edge ring, represented at \(v\), applied after \(\operatorname{diag}(I,u_e I)\).
  The crossing satisfies \(u_e\iota_w(a)u_e^{-1}=\iota_v(a)\) on that edge.
  A unitary change on the outputs is allowed.

Assume that the entries before these unitary changes and transports are bounded at each site, with logarithms of norms as in the statement.
Put \(Z=(X_1;X_2)\) for the vertical stack, \(A_i=X_i^* X_i\), \(T=Z^* Z\), \(\nu_j=\mathrm t_j\pi_{\ker Z_j}\).
By C1287 the two Grams belong to algebras free over the base consisting of the individual incidence blocks over their edge von Neumann algebras and the private scalar matrix blocks.
This uses the reduced path rule for the vertex von Neumann algebras themselves, so the entries need not have finite group support.

Use an arbitrary sequence \(0<s_j\le1\).
Write \(\ell=\mathrm t\log\) on bounded positive invertible matrices.
Take \(R=(T+sI)^{-1}\), \(C=E(R)^{-1}\), with \(E\) the trace-preserving expectation onto the base.
By [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), using [Belinschi, Bercovici and Liu (3.7)](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis), we have
\[
 \begin{split}
             sI&\le C\le(\|T\|+1)I,\\
       \ell(T+sI)&\ge
             \ell(A_1+C)+\ell(A_2+C)-\ell(C)-n .                   \tag{2}
 \end{split}
\]
Indeed the identity uses shifts \(H_i\) with \(sI\le H_i\le C\), \(H_1+H_2=C+sI\), and \(E((A_i+H_i)^{-1})=C^{-1}\).
Increasing both shifts to \(C\) costs at most \(\sum_i\mathrm t(C^{-1}(C-H_i))\le n\) by integrating the trace derivative and using inverse order.
The upper norm bound in (2) has logarithm in \(L\) by the fixed sizes and entry assumptions.
Empty input systems are immediate.

### Matching the optimizing subspaces

Set \(b=[-\log s_j]\).
Apply [C1344 (2)–(3)](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) separately at each vertex using \(C\) on its inputs.
The maximizing subspace is the direct sum of those on the private block and the separate incidence blocks.
Indeed all block signs act on the lattice and the block diagonal trials are exactly the indicated direct sums.
On each incidence the optimizing projection sequence is over the edge ring by agreement.

Now apply C1344 on each edge pair for \(X_2\), with the metric transported by \(\operatorname{diag}(I,u_e I)\).
This is a block sum of the same two metrics represented in the edge algebra, since the base has no couplings between the two incidence blocks.
By the direct sum property the two resulting flags are the very same incidence flags, after identifying their representations.
On private blocks carry the flags from the vertex calculation and count zero rank for \(X_2\).
They need not be over the scalars because the corresponding contribution to \(\ell(A_2+C)-\ell C\) is identically zero.

Use \(W_t\) for the combined flag in the graph group.
The two applications give
\[
 \begin{split}
      [-\ell(C)]&=\int_0^b d(W_t)\,dt,\\
      [\ell(A_i+C)-\ell(C)]&\ge\int_0^b r(X_i W_t)\,dt
                                             \qquad(i=1,2).         \tag{3}
 \end{split}
\]
The ranks here take one rational value on a set in \(\omega\) on each open interval.
Indeed the vertex and edge ranks are computed in their own rings by the kernel projection formula in C1344 and transported by trace-preserving subgroup inclusion and the indicated unitaries.
All finitely many dimension and restriction assertions can be used simultaneously.

For every member of this finite flag we have, at sites in such a set,
\[
   \mathrm{rk}(X_{1,j}|_{W_{t,j}})+\mathrm{rk}(X_{2,j}|_{W_{t,j}})
        \ge\mathrm{rk}(Z_j|_{W_{t,j}})\ge d_j(W_t)-\nu_j .          \tag{4}
\]
The last inequality restricts the kernel within that subspace.
Combining (2)–(4) yields
\[
                    [\ell(T+sI)-\nu_j\log s_j]\ge0 .               \tag{5}
\]
To see this without any restriction on the sequence \(\nu_j\), first take \(b>0\).
Use the finite common refinement in (3) and choose representatives for its endpoints starting at zero and ending at \(-\log s_j\).
On a set in \(\omega\) they are ordered.
Multiply (4) by the actual successive differences and sum before taking classes.
Thus the total subtraction is exactly \(\nu_j(-\log s_j)\) at each such site.
If \(b=0\), this product has zero class since \(0\le\nu_j\le n\), and (5) follows from (2)–(3) with both integrals zero.

The numbers in (5) are bounded above by \(n\log(\|T\|+1)\), of class zero.
Their decreasing limit as \(s_j\downarrow0\) at each site is \(2\mathcal P(Z_j)\), by spectral integration off the kernel.
If this is \(-\infty\) on a set in \(\omega\), choose \(s_j\) on that set making the left expression before brackets smaller than minus a positive sequence of strictly positive class, contradicting (5).
On the set of finite limits, choose the \(s_j\) to approximate those limits within one.
This gives (1) for \(Z\).

### Passing from paths to the stack

Pad a rectangle by zeros to a square without changing \(\mathcal P\).
In each entry of the square introduce two inputs for each edge traversal of each term as in [C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal).
For a term \(a_0 u_{e_1}a_1\cdots u_{e_l}a_l\) applied to a coordinate \(x\), take
\[
           y_l=a_l x,\qquad z_i=u_{e_i}y_i,\qquad
                   y_i=a_i z_{i+1}\quad (i<l),
\]
and add \(a_0 z_1\) at the output.
The original coordinates are private at the base vertex.
Use all the vertex equations and the original output rows for \(X_1\), including terms of length zero.
For \(X_2\) take the equations for \(z_i\), multiplying a reverse crossing equation by the forward unitary to use the chosen orientation.
These rows are the differences on the transported inputs, so use only the scalar integers in the edge rings.

Before the output unitary changes, the auxiliary block is unit triangular in evaluation order.
It has logarithm zero by [triangularity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), and removing it gives \(B_j\).
Its inverse, the two eliminating shears and their inverses have the logarithms of their norms in \(L\), since their entries use fixed lists of sums and products of the given entries and unitaries.
Thus [C726 (4)](Yin_C_A0726_v1.md#changes-of-metric) changes the logarithm by a finite error of class zero.
The kernel dimension multiplying each error is at most the fixed input size.
Since the logarithm on the block diagonal is the sum of the two logarithms with zeros omitted, this proves (1).

### Fixed inputs

For a single graph take constant vertex and edge rings of fixed elements over the corresponding regular closures, and \(L\) the bounded elements.
The dimension and logarithm conditions follow by [C1344, fixed subspaces](Yin_C_A1344_v1.md#fixed-subspaces-over-a-group).
Metrics bounded above by a sequence with logarithm in \(L\) have a common bound after restriction to a set in \(\omega\).
Every group element uses a finite loop, including for infinite graphs by [the path convention of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
Apply (1) to each constant matrix.

For \(k=\mathbb C\), at a projection over the edge von Neumann algebra the last assertion of [C1344](Yin_C_A1344_v1.md#the-measured-matrix) recovers the generic maximizers for the rank filtrations from the ordered ones.
Therefore the incidence assumption in [C399 v4, conclusion 1](Yin_C_A0399_v4.md#the-two-operations) is satisfied at every edge.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-incidences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T01:57 |
| status | open |
| reason | The single graph and revised moving assertions await independent review with the ring requirement on all input labels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single graph, implication for rank filtrations, and sequence assertion (1) including singular inputs. |
| argument | [Argument](#argument) | Equations (2)–(5), matching at incidences, removal of the kernel terms, elimination and fixed case. |
| dependency | [C1344](Yin_C_A1344_v1.md#statement) | Finite flags, logarithmic inequality, direct sums and projection specialization. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and trace preservation. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Incidence placement, freeness over the base, regularized logarithm and path equations. |
| dependency | [BBL21 U1](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior expectation identity used as in C1287 (3). |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm on the unit triangular pivot. |
| dependency | [C726](Yin_C_A0726_v1.md#changes-of-metric) | Change in omitted logarithm under elimination. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Graph group path convention. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Consequences of rank agreement for complex matrices. |

### Decision reviewed-logarithmic-incidences

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:02 |
| status | proved |
| reason | I accept the proof in this version. All vertex entries and labels are required in the indicated rings, excluding the moving counterexample in R1298 to the broader reading of v1. The hypotheses on fixed groups are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single graph, implication for rank filtrations, and sequence assertion (1) including singular inputs. |
| argument | [Argument](#argument) | Equations (2)–(5), matching at incidences, removal of the kernel terms, elimination and fixed case. |
| dependency | [C1344](Yin_C_A1344_v1.md#statement) | Finite flags, logarithmic inequality, direct sums and projection specialization. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and trace preservation. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Incidence placement, freeness over the base, regularized logarithm and path equations. |
| dependency | [BBL21 U1](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior expectation identity used as in C1287 (3). |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm on the unit triangular pivot. |
| dependency | [C726](Yin_C_A0726_v1.md#changes-of-metric) | Change in omitted logarithm under elimination. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Graph group path convention. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Consequences of rank agreement for complex matrices. |
| review | [R1299](../audits/reviews/Yin_R_A1299_v1.md#finding) | Independent verification of the full revised scope and proof, including every path entry, the moving measures, singular elimination and the fixed specialization. |
