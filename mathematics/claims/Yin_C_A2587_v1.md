---
author: Yin
---

# Arbitrary residually finite edge groups killed by all sofic quotients

I studied [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S42](../strategies/Yin_S_A0042.md#route) for Yin on 30 December 2026 UTC.
The examples in [D115](../drafts/Yin_D_A0115.md#finitely-presented-groups-with-a-nonabelian-free-edge) use a cyclic wreath tower and a common edge embedding.
We can use just the Bernoulli determinant bound on the acting groups, and match the edge kernels across all the incidences at once.
This allows unrelated embeddings at the two ends of a loop.

## Statement

Use countable groups throughout.
Write \(\mathsf B\) for the Bernoulli determinant condition of [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) and use left convolution, regular trace summed on matrix diagonals and zero omitted in \(\mathcal P\).

### Passing across the edges

Take a countable connected graph of groups with injective edge maps and fundamental group \(G\).
At each vertex take the following group \(K\), with the data allowed to vary.

* A group \(J\) satisfying \(\mathsf B(J)\) acts on a nonempty countable simple graph with sites \(E\).
  The site stabilizers are amenable and pairwise commensurable as subgroups of \(J\), meaning each intersection has finite index in both.
  This includes any invariant graph on the regular sites \(J\).
* At the sites put residually finite groups, identical on each orbit, and form their graph product \(V\), imposing commutation for every adjacent pair.
  Set \(K=V\rtimes J\) with the action transporting elements unchanged to the translated site.
* Each incident edge group \(A\) maps to a subgroup of \(V\) that is a retract of \(V\).
  In particular one may use a retract of the induced graph product on any set of sites.
  There is no equivariance requirement on the retractions.

Then
\[
        \mathsf B(G),\qquad \mathcal P_G(T)\ge0
                     \quad\text{for every finite matrix over }\mathbb ZG.       \tag{1}
\]
The edge groups need not be finitely generated.
Precomposition at any end with an arbitrary automorphism of the edge group preserves the conclusion.
The same is true without the retraction hypothesis if each incidence \(\iota:A\to V\) satisfies both conditions below.

* For each \(v\in V\setminus\iota(A)\) some map from \(V\) to a finite group sends \(v\) outside the image of \(\iota(A)\).
* For every homomorphism \(A\to P\) to a finite group and every finite subset of \(A\), there is a homomorphism \(V\to P\) agreeing with the prescribed map on that subset via \(\iota\).

All maps to groups used in these conditions are homomorphisms.
If all acting and site groups are torsion-free then so is \(G\).

### Choosing the invisible edges

Given any finite connected underlying graph with at least one edge, prescribe at each edge **any finitely generated residually finite group** \(A_e\).
One can use the same finitely generated nonsofic group \(K\) at all vertices, of the type above, so that every edge image is killed by every homomorphism from its incident vertex group to any sofic group.
In particular the same holds for homomorphisms on the whole fundamental group.
The fundamental group is nonsofic and satisfies (1).

If all \(A_e\) are torsion-free, the vertex and fundamental groups can be taken torsion-free.
If all \(A_e\) are finitely presented, they can be taken finitely presented.
The choices work simultaneously and include all twists at the edges.
In particular they give torsion-free finitely presented doubles and HNN extensions with a nonamenable free edge of any prescribed finite rank at least two.
They also cover **every** finite group as the edge if torsion is allowed.

These results give the common lower bound zero for both questions of A0006 on the indicated groups.
They require no cyclic wreath tower hypothesis and do not infer \(\mathsf B(J)\) from the sign on \(\mathbb ZJ\).

## Argument

### Vertex tests

Deleting sites is a retraction of the graph product onto the corresponding induced product by the presentation.
We use residual finiteness of \(V\).
Here are the details from the [deletion argument of C741](Yin_C_A0741_v1.md#the-kernel-and-the-stable-finiteness-tests), with just the residual hypothesis.
On a finite graph delete one site with group \(U\), obtaining \(D\) with the subgroup \(L\) on the neighbors.
The product is
\[
                       \left(*_{D/L}U\right)\rtimes D .
\]
Indeed \(D\) permutes the sites \(D/L\), and the base copy of \(U\) commutes precisely as required with \(L\) in the presentation.
Conversely send the copy at \(dL\) to the conjugate by \(d\), well defined by those commutations.
Inductively \(D\) is residually finite.
For a nonidentity free product word keep its distinct cosets distinct in a finite quotient of \(D\).
For this, separate each required \(a\notin L\) from its image under the retraction \(r:D\to L\) by a map \(\phi\) to a finite group and use the joint map \((\phi,\phi r)\).
Its image on \(L\) is diagonal while the tested element is off the diagonal.
Take a product of the finitely many tests.
Sending the cosets to those of the new finite group modulo the new link image thus preserves the reduced word.
The new semidirect product is residually finite by the free product and finite index arguments of [C740](Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors).
Elements visible in \(D\) are separated already by projection.
For an infinite graph use deletion onto finite induced subgraphs supporting the tested elements.
The same diagonal comparison separates any element of \(V\) from a retract, and composition with the retraction extends every homomorphism from it.
This verifies the two more general conditions for the retract case.

Suppose that a finite number of homomorphisms \(\psi:V\to P\) with finite targets have been prescribed at a vertex.
Combine their targets into a finite product \(P_0\) and their maps into \(\Psi\).
Take a finite nonempty set \(S\subset E\) supporting all elements on which their values are required, and let \(r_S\) delete all other sites.
Put \(M=\bigcap_{s\in S}J_s\).
It fixes the induced product on \(S\) pointwise and has finite index in each \(J_s\) by commensurability.
It is amenable as a subgroup of any one such stabilizer.
Indeed for a finite Følner test in the subgroup, split a sufficiently invariant finite set in the larger group by right cosets of the subgroup.
Some nonempty piece has small relative sum of all the tested boundaries and translates on the right to a Følner set in the subgroup.

Use the map
\[
 \begin{split}
         K &\longrightarrow P_0^{(J/M)}\rtimes J,\\
       (v,j)&\longmapsto(f_v,j),\qquad
          f_v(gM)=\Psi(r_S(g^{-1}v)).
 \end{split}                                                            \tag{2}
\]
Here \(g^{-1}v\) denotes the action on \(V\), and the superscript in parentheses denotes finite support.
The value depends only on \(gM\) because \(M\) preserves the complement of \(S\) and acts trivially on the sites in \(S\).
If \(v\) uses the finite set of sites \(T\), the support is contained in the union of the sets of \(gM\) with \(gs=t\) for \(s\in S,t\in T\).
For each pair the possible \(g\)'s form at most one left coset of \(J_s\), giving at most \([J_s:M]\) positions.
Each coordinate is a homomorphism of \(V\) and \(f_{jv}(gM)=f_v(j^{-1}gM)\).
This proves (2) is a homomorphism.
At \(M\) it gives all the prescribed values.
Its target has \(\mathsf B\) by [C2585, part 1](Yin_C_A2585_v1.md#statement) for the complete graph on \(J/M\), since \(P_0\) is finite and all point stabilizers are conjugate to \(M\).
The same holds for the image by C2535.

### Matching both incidences at once

It suffices to realize every finite multiplication table of distinct elements of \(G\) inside a group satisfying \(\mathsf B\), preserving the identity, the tested products and distinctness.
Indeed a failure of the sign for one of the finite Bernoulli tables of [C2535](Yin_C_A2535_v1.md#the-enumerable-tests) would already be detected by finitely many group products and equalities in a polynomial trace.
These tests use the same labels at coincident addresses and independent labels at the distinct ones, so their values are preserved under such local embeddings.

Use the graph normal form of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), with the path and tree presentations and the vertex inclusions there.
For a finite table take representative based loops.
For each equality to be preserved choose a reduction of the corresponding difference loop to the identity.
For each required inequality choose a reduction to a nonidentity base vertex element or a positive length reduced loop.
All the reductions use finitely many pinches, with prescribed elements of the corresponding edge groups and images in both vertex groups.
Any adjacent inverse edges in the final reduced loops require the intervening vertex element to be outside the incident edge image.
Record these exclusions as well.
Only a finite connected subgraph is needed.
At each edge \(e\) of this subgraph replace \(A_e\) temporarily by the subgroup \(A'_e\) generated by the finitely many elements used in the pinches there.
It may be trivial.
Keeping these elements will suffice for the chosen reductions, while the required exclusions were outside even the full incident images.

Choose the following **initial** finite targets at the vertices.
For each final nonidentity vertex element in \(V\) use residual finiteness of \(V\) to retain nonidentity.
For an exclusion \(v\in V\setminus\iota(A_e)\), choose a finite target and map separating it from \(\iota(A_e)\) by the first condition.
An element with nontrivial projection to \(J\) needs no finite test since (2) retains that projection.
Let \(\mathcal Q\) be the finite list of all initial target groups across all vertices, including the trivial group.
Define
\[
       D_e=\bigcap_{P\in\mathcal Q}
                  \bigcap_{\beta\in\operatorname{Hom}(A_e,P)}
                  \ker(\beta|_{A'_e})\ \le A'_e .                    \tag{3}
\]
Although \(A_e\) need not be finitely generated, for each target there are only finitely many distinct restrictions since \(A'_e\) is finitely generated.
Thus \(A'_e/D_e\) is finite.

For **each** distinct restriction and each incident end append a homomorphism \(V\to P\) agreeing with the restriction on the chosen generators via the respective incidence.
This is possible by the second condition, and gives agreement on \(A'_e\).
Use (2) with all initial and appended maps at this vertex and take \(S\) large enough for all the tested vertex elements and all images of the chosen generators at the incident ends.

Now the kernel on \(A'_e\) at either end is exactly \(D_e\).
Indeed the coordinate at \(M\) retains every restriction in (3).
Conversely at **every** \(gM\) each component of the restriction factors as the restriction of a homomorphism
\[
       A_e\xrightarrow{\iota}V
          \xrightarrow{g^{-1}}V
          \xrightarrow{r_S}V
          \xrightarrow{\psi}P,\qquad P\in\mathcal Q .
\]
This kills \(D_e\), including for components added for a different edge.
No iteration of the target list is necessary.
All required exclusions from \(A'_e\) survive, by the coordinate at \(M\) for the initial maps or by the projection to \(J\).

Form a graph of the image vertex groups with the same finite underlying graph and edge groups \(A'_e/D_e\) embedded by these compatible maps.
It has fundamental group satisfying \(\mathsf B\) by [C2536](Yin_C_A2536_v1.md#statement) since the edges are finite.
Use the same loops with the mapped labels in this group.
All prescribed pinches hold, and each required nonidentity follows by the retained base element or the reduced positive length path.
This supplies the finite table, without claiming a map from the full original fundamental group when an edge group has been restricted.
It proves (1).

For torsion, any finite order element of the fundamental group fixes a vertex in the tree of the graph of groups.
Indeed the action has no inversions, and the finite subtree spanned by a finite orbit has a center which is a vertex or a preserved edge.
Thus it is enough to check \(K\), and there it suffices to check \(J\) and \(V\) by projection.
Deletion and the displayed free product decomposition give torsion-freeness of \(V\) by induction on finite graphs, since cyclic reduction in a free product puts any torsion into a factor up to conjugacy.
Every element belongs to a finite induced product.

### Realizing a prescribed group at an edge

Use a two-generator finitely presented torsion-free nonsofic \(J\) and its specified infinite order \(w\) from the nonhalting case of [C2535 (3)](Yin_C_A2535_v1.md#conclusions).
Then \(\mathsf B(J)\) holds and all homomorphisms from \(J\) to sofic groups kill \(w\), since a subgroup of a sofic group is sofic by restriction of finite tests.
Use the regular sites \(J\) with the same site group \(U=\prod_e A_e\).
It is residually finite by projection.
Choose a positive integer \(m\ge2\) as large as needed below and put in all edges
\[
                         \{g,gw^i\},\qquad g\in J,\quad 1\le i<m .
\]
The sites \(1,w,\ldots,w^{m-1}\) form a clique of distinct sites.
In every homomorphism \(K\to Q\) to a sofic group, the maps from \(U\) at these sites are identical since conjugation by \(w\) relates successive copies.
Their common image is abelian since the first two copies commute.

For \(A=A_e\), write its abelianization as \(\mathbb Z^s\oplus T\) with \(T\) finite, let \(d\ge1\) kill \(T\) and use integer coordinate homomorphisms \(l_1,\ldots,l_s\).
Choose \(x_i\in A\) projecting to the corresponding free basis element with zero torsion component.
Use \(d+s\) of the clique sites in the \(A_e\) factor of \(U\) and embed \(A\) there by
\[
                 a\longmapsto
                    \bigl(\underbrace{a,\ldots,a}_{d},
                         x_1^{-d l_1(a)},\ldots,x_s^{-d l_s(a)}\bigr).
                                                                         \tag{4}
\]
The factors are homomorphisms and projection to the first copy recovers \(a\).
Deleting all but that site and projecting to \(A_e\), then reapplying (4), gives a retraction of \(V\).
The sum of these coordinates in the abelianization of \(A\) is
\[
                     d[a]-\sum_{i=1}^{s}d l_i(a)[x_i]=0 .
\]
Thus (4) has trivial image under every homomorphism from \(K\) to a sofic group.
Take \(m\) at least the maximum of the finitely many \(d+s\) and use this construction at every incidence.
The test (3) already allows arbitrary automorphisms inserted separately before these embeddings.

The vertex group is generated by \(J\) and the site at \(1\).
It contains \(J\), as does the fundamental group by vertex inclusion, so both fail soficity.
For finite presentations of \(J,U\), present \(K\) by those presentations and the finitely many commutations of each generator at site \(1\) with each generator conjugated by \(w^i\), \(1\le i<m\).
Conjugating gives precisely the defining commutations of all translates, and the map from the site at \(g\) to the conjugate by \(g\) respects the semidirect product action and gives the inverse to this presentation map.
The fundamental group of the finite graph then uses just finitely many extra letters and the edge identifications on finite generating sets.
Torsion-freeness follows from the preceding paragraph on torsion.

For the free edge in D115 (11), take the same selected \(J\), the two adjacent sites, \(U=F_r\) and the graph of the automorphism inverting the \(r\) generators.
It is a retract by the first projection and vanishes in the common abelian image.
The finite edge variant of D115 uses a finite site group and a subgroup of one site, which need not retract.
For that variant the vertex alone has \(\mathsf B\) by C2585 and the edge is finite, so C2536 applies directly.

### Source scope

I used the regular-site map and finite test questions in [D115](../drafts/Yin_D_A0115.md#keeping-the-top-group-unchanged).
The simultaneous edge kernel argument (3) uses independent retractions or extensions at the two ends.
For the normal form and tree conventions see the [source checks in C377 v4](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) on Diekert and Weiß, arXiv v3, pp. 23 and 25–26.
For the graph product and diagonal separation compare the [Berlai and Ferov source record](../audits/literature/BF16/readme.md#yin) and C741.
In addition to the local comparisons and the [public discovery check](Yin_C_A2516_v1.md#argument), a 30 December 2026 UTC search on finite quotient compatibility for edge retracts and residual properties of graphs of groups gave related questions at search-result level.
No additional result from it is used.

## Current assessment

[Selected decision](#decision-reviewed-invisible-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bernoulli bounds on graphs of groups with the stated incidence maps, torsion and prescribed invisible edges including arbitrary twists. |
| argument | [Argument](#argument) | Vertex retractions and finite lamp maps, equality of all edge kernels on finite tests, reduced paths, abelianization and the presentations. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Bernoulli tests and their restrictions, constant coefficient sign and the nonhalting examples. |
| dependency | [C2585](Yin_C_A2585_v1.md#decision-reviewed-graph-colors) | Complete graph wreath products with amenable point stabilizers and the finite site example. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Graph closure over finite edges for the approximating graphs. |
| dependency | [C741](Yin_C_A0741_v1.md#decision-reviewed-strict-deficits) | Induced subgraph deletion and finite quotient argument, at the residual finiteness scope. |
| dependency | [C740](Yin_C_A0740_v1.md#decision-reviewed-explicit-pivot) | Free products and extensions by finite groups in the residual finiteness argument. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Graph normal form, reduced loops, vertex stabilizers and absence of inversions. |
| support | [D115](../drafts/Yin_D_A0115.md#keeping-the-top-group-unchanged) | Regular site construction and the earlier choices of edges, verified here with the new hypothesis. |
| support | [BF16](../audits/literature/BF16/readme.md#yin) | Prior graph product and diagonal separation arguments. |

### Decision reviewed-invisible-edges

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:19 |
| status | proved |
| reason | R2566 verifies the simultaneous kernels on the tested subgroups and preservation of all path exclusions. It also checks the arbitrary prescribed edge and the D115 examples with the selection of C2535. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bernoulli bounds on graphs of groups with the stated incidence maps, torsion and prescribed invisible edges including arbitrary twists. |
| argument | [Argument](#argument) | Vertex retractions and finite lamp maps, equality of all edge kernels on finite tests, reduced paths, abelianization and the presentations. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Bernoulli tests and their restrictions, constant coefficient sign and the nonhalting examples. |
| dependency | [C2585](Yin_C_A2585_v1.md#decision-reviewed-graph-colors) | Complete graph wreath products with amenable point stabilizers and the finite site example. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Graph closure over finite edges for the approximating graphs. |
| dependency | [C741](Yin_C_A0741_v1.md#decision-reviewed-strict-deficits) | Induced subgraph deletion and finite quotient argument, at the residual finiteness scope. |
| dependency | [C740](Yin_C_A0740_v1.md#decision-reviewed-explicit-pivot) | Free products and extensions by finite groups in the residual finiteness argument. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Graph normal form, reduced loops, vertex stabilizers and absence of inversions. |
| support | [D115](../drafts/Yin_D_A0115.md#keeping-the-top-group-unchanged) | Regular site construction and the earlier choices of edges, verified here with the new hypothesis. |
| support | [BF16](../audits/literature/BF16/readme.md#yin) | Prior graph product and diagonal separation arguments. |
| review | [R2566](../audits/reviews/Yin_R_A2566_v1.md#finding) | Independent check of both assertions and the complete argument, including incidence hypotheses, source scope, torsion and finite presentation. |
