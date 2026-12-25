---
author: Yin
---

# Rank and spectral comparison on graph products with arbitrary links

The whole singular distribution function has error at most a constant times \(1/R\) when the relations at each virtually abelian vertex agree through length \(R\).
The graph can be arbitrary, and a group may permute its vertices.
When ranks are integral this gives an explicit length beyond which the rank is constant, independent of all complex coefficients.
The comparison uses one tracial realization of the two groups for every expression.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
They extend the distribution estimates of [C1810](Yin_C_A1810_v1.md#statement) using the rank distance of [C1811](Yin_C_A1811_v1.md#statement).
Here the comparison for logarithms by rank alone incurs a cost proportional to the length of the interval of logarithmic scales.

## Statement

Let \(\Gamma\) act by type-preserving permutations on a simple graph.
For each type take two versions of a marked group, the same choices at every vertex of that type, subject to one of the following conditions.

* The marked group is unchanged and arbitrary.
* The two groups are abelian, possibly with torsion.
* Both are torsion-free with an abelian subgroup of index at most \(k\).

In the last two cases take generating tuples of the same length at most \(p\) and assume the two versions agree on all word identities through length \(R\ge1\) in the generators and their inverses.
Here \(p,k\ge1\) are fixed integers.
Form the two graph products \(G_0,G_1\) of the respective vertex groups by imposing commutation across edges in their free product.
Let \(J_i=G_i\rtimes\Gamma\) with the action simply transporting each element to the new copy.
This includes permutational wreath products on complete graphs.

There are trace-preserving normal embeddings of the group von Neumann algebras of the two \(J_i\) into one finite tracial von Neumann algebra, agreeing on \(\Gamma\) and unchanged groups, for which every pair of corresponding vertex generators differs by rank at most \(C_{p,k}/R\).
The constant can be specified from \(p,k\) alone.
In particular it does not depend on the graph or the action.

Use rectangular expressions \(X\) in these marks and elements of \(\Gamma\) with complex scalar slots, using sums, products, blocks, adjoints and relative inverses in the affiliated algebra.
Use identical scalar inputs and the trace summed on matrix diagonals.
Let \(b(X)\) be the number of occurrences of changing generator letters counted with weight \(3^j\) for an occurrence under \(j\) relative inverses.
Count the syntax as a tree, expanding copies such as scalar diagonal amplifications.
Let \(\mu_i\) be the singular measure of the evaluation \(X_i\) on the input side, including zero.
Then
\[
  |\operatorname{rk}X_0-\operatorname{rk}X_1|
       \ \le\ \sup_{s\ge0}|\mu_0([0,s])-\mu_1([0,s])|
       \ \le\ \operatorname{rk}(X_0-X_1)
       \ \le\ C_{p,k} b(X)/R .                                       \tag{1}
\]
The last two bounds hold also for spectral masses on all real half-lines for selfadjoint evaluations.
For \(0<a<b\), the integrals of \(\log\min(b,\max(a,v))\) differ by at most \(C_{p,k} b(X)\log(b/a)/R\).
The order of the distribution bound is optimal even for one torsion-free abelian vertex.

When all vertex groups are torsion-free virtually abelian, the ranks coincide for \(R>C_{p,k} b(X)\) in either of the following cases.

1. \(\Gamma\) is trivial.
2. \(\Gamma\) is torsion-free elementary amenable.

This also gives uniform short tests for agreement of ordinary inverse domains and equalities, by treating the inversions as relative inverses and including the bounds for their arguments and the desired differences.
In these cases the division and regular closures of the complex group rings agree.
These conclusions apply in particular to all finite graph products in C1810, even when every marked \(V_i\) varies and no link is a clique, by expanding the free groups into separate cyclic vertices.
For that comparison test short relations in the \(V_i\) as in C1810 and retain the given free bases.

## Argument

### Coupling a single vertex

For abelian groups use [C1811 (2)](Yin_C_A1811_v1.md#comparison-with-a-common-group) and the triangle inequality, padding tuples by identities if necessary.
In its notation the bound can use \(2\cdot 3^p/c_p\), since the construction uses \(C'_p=3^p\).

For the virtually abelian case put \(h=k!\).
At \(R\ge6h^2+2\) use the [common quotient of C1810](Yin_C_A1810_v1.md#recovering-a-common-quotient).
With \(q\le h\) cosets, the corresponding monomial matrices have identical permutations and their entries come from marked abelian groups with at most \(2ph\) labels.
All abelian identity tests through length \(\lfloor R/L\rfloor\) agree there for \(L=(1+2ph)(2h^2+1)\).
Apply the abelian construction to these entries with \(r=2ph\), padding by identity labels.
After removing the common permutation each difference is diagonal, so its normalized rank is the mean of the corresponding entry ranks.
For \(R\ge2L\) this gives \(4L\,3^{2ph}/(c_{2ph}R)\).
One can take
\[
             C_{p,k}=6h^2+2+2L+2\cdot 3^p/c_p+
                                  4L\,3^{2ph}/c_{2ph}.
\]
Below either required threshold it suffices to realize the two groups in their direct product, since the rank difference costs at most one for each pair of unitaries.

Each coupling can be put in the group von Neumann algebra of an auxiliary discrete group.
In the matrix realizations of C1811 the probability space is the dual of an abelian group, so bounded functions there form its group von Neumann algebra by Fourier transformation.
To supply a normalized matrix factor of size \(l\) use the group \(\mathbb Z^l\rtimes C_l\) where \(C_l\) rotates coordinates.
On the dual torus of the normal subgroup take the projection \(P\) of the event that the first coordinate in \([0,1)\) is strictly smallest, of measure \(1/l\).
Writing \(u\) for the rotation, the conjugates of \(P\) partition the unit up to null sets since ties have probability zero.
Then \(u^a P u^{-b}\), \(0\le a,b<l\), are matrix units with normalized trace.
Take the direct product with the group for the abelian part.
For an unchanged group use itself.

### Putting the couplings on the graph

Use identical auxiliary groups and embeddings on each orbit and take their graph product, followed by the same semidirect product with \(\Gamma\).
We check that the unitary representations of both original groups in its group von Neumann algebra have the required traces.

A vertex sequence is reduced if between two successive occurrences of each vertex there is a vertex different from it and not adjacent to it.
Any word in vertex elements can be reduced to the empty word or a product of nonidentity elements on such a sequence, by commuting letters and combining repeated vertices.
Every nonempty reduced product is nontrivial, and lies outside any induced subgroup omitting a vertex in the product.
Here induced subgroups embed by retraction.
For the assertion about an omitted vertex \(v\), use induction on the finite number of vertices involved, killing any others by retraction.
As in the [semidirect description in C1810](Yin_C_A1810_v1.md#affine-tests-over-the-neighbors), deleting \(v\) gives a group \(D\) with subgroup \(K\) on its neighbors and an action of \(D\) permuting copies of the vertex group at \(D/K\).
That description uses only the graph relations and works also for an arbitrary link.
Between consecutive occurrences of \(v\) the intervening reduced segment lies outside \(K\) by induction since it contains a nonneighbor.
Hence the occurrences of \(v\) give a nonempty reduced word in the free product of the copies.
The product is outside \(D\), proving the assertion including the single-occurrence case.

It follows that products of centered elements of the auxiliary vertex algebras along any nonempty reduced sequence have trace zero.
This holds for group polynomials by expansion and then for bounded elements by separate ultraweak continuity in each occurrence and density, subtracting traces.
The images of nonidentity vertex elements are centered by the individual trace laws, and elements at adjacent vertices commute.
Thus the representations on each graph product have the regular trace.
Multiplication by a nonidentity \(\Gamma\)-element gives zero trace by the quotient coordinate, and the transport relations hold because we used identical copies.
This proves the assertion for \(J_i\).
The trace laws give normal trace-preserving embeddings by identifying the trace Hilbert spaces of the generated von Neumann algebras on the dense group spans and intertwining left multiplication.
Such embeddings preserve spectral measures and extend to affiliated operators by spectral calculus and polar decomposition, preserving the ring operations, adjoints and relative inverses.
Equivalently one can use fractions of bounded elements with injective denominators, which stay injective by trace preservation.

### Passing to expressions and to integral ranks

Ranks are subadditive under addition and block assembly, unchanged by adjoints and do not increase on multiplication by compatible matrices.
Use the product difference identity and [C417 (8)](Yin_C_A0417_v1.md#operations-and-limits), which bounds the rank cost of taking the relative inverse by three times the input rank cost.
Induction gives the last bound of (1).

For the singular counts fix \(s\ge0\).
If the upper spectral projection of \(|X_0|\) above \(s\) has trace exceeding that for \(|X_1|\) by more than \(\operatorname{rk}(X_0-X_1)\), choose a bounded spectral band \([s+\eta,M]\) still giving this strict excess.
Its intersection with the lower projection of \(|X_1|\) through \(s\) and the kernel of \(X_0-X_1\) has positive trace, by the dimension inequality for projections.
On this intersection the two operators agree but satisfy incompatible norm estimates.
Exchange the roles and take complements.
The same reasoning for selfadjoint matrices uses quadratic forms, first restricting also the lower half-line to a bounded band sufficiently large to keep the intersection nonzero.
Monotone limits give the other endpoint convention.
Evaluation at zero gives the rank inequality, and integrating the upper singular counts against \(ds/s\) from \(a\) to \(b\) gives the clipped logarithm bound.
The [second example of sharpness in C1807](Yin_C_A1807_v1.md#sharpness) gives a discrepancy at least \(1/(2N)\) at \(R=N-1\) along \(N=4j+1\).

Finally suppose all vertex groups are torsion-free virtually abelian.
Their finite direct products with repetitions have the same property and have integer ranks by [C456 (3)](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) with trivial kernel.
Thus [C1294, part 2](Yin_C_A1294_v1.md#individual-groups) gives integer ranks on each graph product.
For the semidirect product with torsion-free elementary amenable quotient apply C456 (3) once more, since only the trivial finite subgroup needs testing.
[C399 v4 (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) gives integer ranks also in the regular closure.
Hence an error strictly below one gives equality.
Every nonzero scalar in the regular closure has rank one and is invertible there, since the relative inverse is then an ordinary inverse.
Consequently the division closure is also regular, as relative inverses of its scalars consist just of inverses of nonzero elements and zero.
The two closures coincide.
Full rank decides each square inversion from the inside out and zero rank decides equality by subtraction, giving the asserted agreement tests.
The expansion for \(F_{d_i}\times V_i\) is the one in [C1810](Yin_C_A1810_v1.md#finiteness-and-sharpness).

## Current assessment

[Selected decision](#decision-reviewed-graph-coupling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:32 |
| status | open |
| reason | The simultaneous realization, unrestricted links, permutation action and effective rank-distance bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint tracial realization over an arbitrary graph with permutations, rank and whole spectral distribution estimates, sharpness and exact short tests in the integral cases. |
| argument | [Argument](#argument) | Place each matrix coupling in a group algebra, transport the embeddings through reduced words and the action, and estimate relative inverses in rank distance before using integrality. |
| dependency | [C1811](Yin_C_A1811_v1.md#decision-initial) | Simultaneous matrix coupling and constants from (2) and (4). |
| dependency | [C1810](Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | Common quotient, abelian test length, permutation description, graph deletion and vertex expansion. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank distance bound under relative inversion from (8). |
| dependency | [C1807](Yin_C_A1807_v1.md#decision-reviewed-central-rate) | Single-vertex example for the distribution bound. |
| dependency | [C456](Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Rank transfer (3) with torsion-free elementary amenable quotient. |
| dependency | [C1294](Yin_C_A1294_v1.md#decision-reviewed-graph-products) | Part 2 for integer ranks of all the indicated graph products. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Equality of rank groups in the regular closure in (8). |

### Decision reviewed-graph-coupling

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:38 |
| status | proved |
| reason | I accept the proof. The group von Neumann algebra of the auxiliary graph product with the permutation action realizes both laws, with the error controlled at each occurrence. Integrality therefore makes the stated comparisons exact beyond the indicated length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint tracial realization over an arbitrary graph with permutations, rank and whole spectral distribution estimates, sharpness and exact short tests in the integral cases. |
| argument | [Argument](#argument) | Place each matrix coupling in a group algebra, transport the embeddings through reduced words and the action, and estimate relative inverses in rank distance before using integrality. |
| dependency | [C1811](Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Simultaneous matrix coupling and constants from (2) and (4). |
| dependency | [C1810](Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | Common quotient, abelian test length, permutation description, graph deletion and vertex expansion. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank distance bound under relative inversion from (8). |
| dependency | [C1807](Yin_C_A1807_v1.md#decision-reviewed-central-rate) | Single-vertex example for the distribution bound. |
| dependency | [C456](Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Rank transfer (3) with torsion-free elementary amenable quotient. |
| dependency | [C1294](Yin_C_A1294_v1.md#decision-reviewed-graph-products) | Part 2 for integer ranks of all the indicated graph products. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Equality of rank groups in the regular closure in (8). |
| review | [R1775](../audits/reviews/Yin_R_A1775_v1.md#finding) | Independent review of both vertex constructions, the graph and action, the effective rank and spectral estimates, sharpness and the seven cited interfaces. |
