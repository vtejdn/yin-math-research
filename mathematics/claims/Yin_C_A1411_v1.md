---
author: Yin
---
# Amalgams of groups acting freely on bounded-valence hyperbolic graphs

A vertex group may act freely on the vertices of a hyperbolic graph without having any finite generating set.
In this situation one can attach another such group along two quasiconvex orbits if the subgroup is almost malnormal on just one side.
The construction preserves quasiconvexity for further attachments.
No bound on the number of vertex orbits is needed.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S2](../strategies/Yin_S_A0002.md#route).
It supplies a geometric step for the cyclic coefficient construction and extends the rooted case of [C1356](Yin_C_A1356_v1.md#two-trees-and-a-sufficient-condition).
The word-hyperbolic vertex hypothesis in the application of [Dahmani](../audits/literature/Dah03/readme.md#yin) there need not hold here.
We construct connected paths for [Bowditch's criterion](../audits/literature/Bow14/readme.md#yin).

## Statement

### A single amalgam

Use [Coulon and Osin's graph description](../audits/literature/CO19/readme.md#yin) of \(\mathcal P_0\).
Each group comes with a left action on a nonempty connected bounded-valence hyperbolic graph that is free on vertices.
Call an orbit quasiconvex if geodesics joining its vertices stay at uniformly bounded distance from it.
We impose this on the orbit of a subgroup in the given graph.
The choice of starting vertex does not matter since any two such orbits lie at bounded Hausdorff distance and geodesic quadrilaterals are uniformly slim.

Let \(A,B\) have such actions on \(X,Y\), respectively.
Let \(C\) embed in both groups with quasiconvex orbits and assume
\[
           C\cap aCa^{-1}\text{ is finite for every }a\in A\setminus C.
                                                               \tag{1}
\]
Then \(P=A*_C B\) belongs to \(\mathcal P_0\).
Its graph can be chosen to contain \(X,Y\) equivariantly as quasi-isometrically embedded quasiconvex subgraphs, with the respective actions of \(A,B\).
Every quasiconvex subgroup orbit in either graph stays quasiconvex for that group of isometries on the new graph.

In particular every infinite cyclic subgroup in a group with such an action has a quasiconvex orbit.
In a torsion-free vertex group each nonidentity element belongs to a unique maximal infinite cyclic subgroup and this subgroup is malnormal.

### Trees and integer ranks

In a finite tree of groups suppose the vertex actions are as above and all incident edge images have quasiconvex orbits.
Allow any order of assembling the vertices by joining two connected pieces at a time along an edge.
Suppose there is one order in which at each joining the edge subgroup is almost malnormal in at least one of the two groups already assembled.
Then the resulting group belongs to \(\mathcal P_0\), retaining quasiconvexity of the vertex graphs and the indicated orbits.
Two sufficient cases are useful.

1. With a choice of root, each edge image is almost malnormal in the vertex group at the end farther from the root.
2. In a bipartition, at each vertex on the first side the family of incident subgroups is almost malnormal.
   This means (1) for each subgroup and finite intersection of one subgroup with every conjugate of another, including when the conjugating element is the identity.
   The second side needs only the orbit condition.

Now let \(J\) be the fundamental group of any connected graph of groups with injective edge maps and with the vertex and orbit hypotheses above.
As in [C1356](Yin_C_A1356_v1.md#passage-to-the-ordinary-cover), pull the groups back to the ordinary universal covering tree of the underlying graph.
Require the joining condition for each finite subtree there, allowing different orders.
Every torsion-free subgroup \(K\le J\) has integral ranks for all finite complex group-ring matrices, with the group trace summed on matrix diagonals.
Its division closure in \(L^0(\mathcal N(K))\) is a division ring equal to its star-regular closure.
For finitely generated \(K\) the [unrestricted commutator test of C131](Yin_C_A0131_v1.md#statement) holds on every finite marking.

## Argument

### Quasiconvex sets and nearest points

All distances in a vertex graph are intrinsic unless otherwise specified.
Use geodesics between vertices and enlarge slimness constants to allow rounding to vertices.
Fix common bounds \(\delta\ge1\) for triangle slimness and \(r\) for the quasiconvexity of the orbits under discussion.
Only the two actions and one orbit at each end of a single amalgamation will be needed at a time.

A quasiconvex orbit \(Co\) with trivial stabilizer is quasi-isometric, by the orbit correspondence, to \(C\) with a finite generating set.
Indeed, approximate a geodesic between two orbit points at each vertex by an orbit point within \(r\), retaining the endpoints.
The successive increments are among the finitely many elements moving \(o\) at most \(2r+1\), by bounded valence and freeness.
These generate and give the required length estimates in both directions.
In particular the bijection between the two orbits of \(C\) in the two graphs is a quasi-isometry, since any two finite generating sets have comparable word metrics.

For a nonempty quasiconvex set \(D\) of vertices, a nearest point \(p\) of \(D\) to \(b\), and \(a\in D\), the two segments
\[
                        [b,p]\cup[p,a]
\]
have uniformly bounded Hausdorff distance from \([b,a]\).
In fact a point \(w\) on \([b,p]\) has distance \(d(w,p)\) from \(D\).
Thus the part farther than \(r+\delta\) from \(p\) cannot be \(\delta\)-close to \([p,a]\).
Triangle slimness gives a point of \([b,a]\) within \(r+2\delta+2\) of \(p\), using \(b\) itself for a short segment.
Joining \(p\) to that point and applying slimness twice proves the assertion.

Consider two such sets \(D,E\) for which
\[
              \operatorname{diam}\big(N_s(D)\cap N_s(E)\big)
                   \le M(s) \qquad(s\ge0),                         \tag{2}
\]
using zero for an empty intersection.
Then all nearest points in \(D\) of all points of \(E\) together have bounded diameter.
For \(b,b'\in E\) with respective nearest points \(p,p'\in D\), consider the quadrilateral with sides \([p,p'],[p',b'],[b',b],[b,p]\).
A point of \([p,p']\) within \(2\delta\) of \([p,b]\) must be within \(r+4\delta\) of \(p\), by the same distance formula on \([p,b]\).
The other end is identical.
The remaining middle interval lies within \(r+2\delta\) of both sets and has bounded diameter by (2).

Choose a closest pair \(p\in D,q\in E\), available since distances are integers.
For **any** \(a\in D,b\in E\) it follows that
\[
                     [a,p]\cup[p,q]\cup[q,b]                       \tag{3}
\]
has uniformly bounded Hausdorff distance from \([a,b]\).
Use the nearest point of \(b\) in \(D\), which is at bounded distance from \(p\), and then use \(q\) as a nearest point of \(p\) in \(E\).
Changing one endpoint of a geodesic by a bounded amount costs a bounded Hausdorff distance by triangle slimness.
This proof includes singleton sets, which automatically satisfy (2) against any other set with \(M(s)=2s\).

### The graph and the paths

Choose \(o\in X,\ u\in Y\).
Use the Bass–Serre tree with vertices the left cosets of \(A,B\) in \(P\) and edges the left cosets of \(C\), as in [C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction).
Over the vertices put the copies of \(X,Y\) in \(P\times_A X\) and \(P\times_B Y\).
For each \(g\in P\) join \([g,o]\) to \([g,u]\) by a single edge.
The resulting graph \(Z\) is connected and carries the left action of \(P\), free on vertices.
At most one new edge ends at any given vertex by freeness at \(o,u\), so the valence stays bounded.
Over each tree edge these new edges match two translates of the orbits of \(C\) by the quasi-isometry above.

If a geodesic in one vertex graph joins two points of such an orbit, its Hausdorff distance in \(Z\) from a geodesic in the other graph joining the matched points is uniformly bounded.
Indeed, approximate the first geodesic at unit steps by the orbit as above and transfer the points by the matching.
The transferred sequence is a quasi-isometric embedding of an integer interval since the first approximations displace points by at most \(r\).
Joining successive terms by geodesics on unit parameter intervals gives a quasi-geodesic with uniform constants, since each step has bounded length.
Apply [Bridson and Haefliger, III.H.1.7](../audits/literature/BH99/readme.md#yin) in the second graph.
All the approximations, matchings and interpolations cost uniformly bounded distances in \(Z\).

At a copy of \(X\) the orbits corresponding to any two distinct incident tree edges satisfy (2) uniformly.
By translation they are \(Co\) and \(aCo\) with \(a\in A\setminus C\).
Points of the common \(s\)-neighborhood give \(c,d\in C\) with \(d_X(co,ado)\le2s\).
There are only finitely many possible \(k=c^{-1}ad\) since \(d_X(o,ko)\le2s\).
For each fixed pair of such values \(k,k'\) the set
\[
                            C\cap kC(k')^{-1}
\]
is empty or a translate of the finite group \(C\cap kCk^{-1}\), since \(k\notin C\).
For any two choices corresponding to the same \(a\), we have \(c^{-1}c'=k d^{-1}d'(k')^{-1}\).
This bounds the distance between \(co,c'o\) independently of \(a\), proving (2).
No analogous intersection condition is used at \(Y\).

For two vertices of \(Z\), follow the simple path in the tree between the corresponding vertex graphs.
In each copy of \(X\) on this path use the geodesic joining a closest pair on its two incident matching orbits.
For an endpoint in this copy use the singleton endpoint in place of its missing orbit.
Cross the matching edges at the chosen points.
In each copy of \(Y\) use the geodesic between the resulting points or prescribed endpoints.
For endpoints in a single graph take its intrinsic geodesic.
Make all geodesic and closest-pair choices once for each unordered local input, including the orbit incidences.
These paths are connected and have diameter at most one for endpoints at distance at most one, since a matching edge has its prescribed point on the matching orbit.

### Triangles

For three vertices take the median of their three positions in the tree.
The routes have common outer portions from each endpoint, with the same local choices until the first dependence on the other endpoint.
If the median is of type \(Y\), the paths agree along each arm right up to their arrival points in the median graph.
The three middle parts form a geodesic triangle there.

Suppose the median is of type \(X\).
On each nonempty arm the choices are common up to the point \(v\) of entry into the last \(Y\) before the median.
This can be the original endpoint.
In this \(Y\) choose a nearest point of its matching orbit toward the median to \(v\).
Let \(a\) be the matched point in the median graph.
For an empty arm use the endpoint itself as \(a\) and its singleton as the corresponding set.

For either route from this arm the last segment in \(Y\) ends on the matching orbit.
By the nearest point assertion it is at bounded Hausdorff distance from the union of a fixed geodesic to the chosen nearest point and a geodesic along the two orbit endpoints.
Replace the latter by the geodesic between their matches in \(X\) using the preceding transfer.
Thus each route, up to bounded Hausdorff distance in \(Z\), has common outer parts ending at the fixed points \(a\) and a middle part of the form (3) in the median graph.
The two incidences of nonempty arms there are distinct.
By (2) and (3) the middle parts are uniformly close to the sides of a single geodesic triangle.
The constants do not accumulate along the tree, since only these last pieces have changed.
This proves uniform slimness also when two or three of the original positions equal the median.

[Bowditch, Proposition 3.1](../audits/literature/Bow14/readme.md#yin) gives hyperbolicity of \(Z\) and a uniform Hausdorff bound between every designated path and every ambient geodesic with the same endpoints.
In particular the vertex graphs are quasiconvex and so are the original quasiconvex orbits.
For the latter assertion use the designated intrinsic geodesic between any two orbit points.

To see the quasi-isometric embedding, first fix a number \(L\) of steps.
An ambient path of at most \(L\) steps with endpoints in the same vertex graph has intrinsic endpoint distance bounded in terms of \(L\).
Induct on \(L\), simultaneously for all the copies.
Replace each excursion from that graph up to its first return.
The two crossing edges are over the same tree edge, and their other endpoints in the adjacent graph are joined by at most \(L-2\) steps.
By induction and the uniform quasi-isometries of matched orbits the excursion can be replaced by an intrinsic path of bounded length.
There are at most \(L\) excursions.
Now take an ambient geodesic joining two points of the same vertex graph and approximate its vertices inside that graph using quasiconvexity, retaining the endpoints.
The bound just proved for a fixed \(L\) bounds every intrinsic step.
This proves the assertion.

### Cyclic orbits and successive attachments

The actions in the statement are uniformly proper even on the unit-edge length spaces, by bounded valence and freeness on vertices.
For an infinite-order element \(g\) use [Coulon and Osin, Section 2](../audits/literature/CO19/readme.md#yin).
It is loxodromic and has an invariant strongly quasiconvex cylinder with bounded quotient under its unique maximal virtually cyclic subgroup \(E(g)\).
Since \(\langle g\rangle\) has finite index there, any one cyclic orbit lies at bounded Hausdorff distance from the cylinder.
Their quasiconvexity convention bounds distance to the cylinder on each geodesic between its points since the Gromov product at a point of the geodesic is zero.
Thus the cyclic orbit is quasiconvex by slim quadrilaterals.

For clarity a torsion-free infinite virtually cyclic group is cyclic.
Pass to a normal finite-index infinite cyclic subgroup by taking the core.
No element can invert its generator since a nonidentity element has a nonzero power in the subgroup and commutes with that power.
Write \(c\) for the central generator, \(r_i\) for a transversal, and \(gr_i=r_{\pi_g(i)}c^{n_i(g)}\).
Then \(g\mapsto\sum_i n_i(g)\) maps to \(\mathbb Z\) homomorphically and is nonzero on every nonidentity element by the same power argument.
In this case \(E(g)\) is therefore the unique maximal cyclic subgroup containing \(g\).
An infinite intersection with a conjugate forces equality by uniqueness, and its normalizer preserves the endpoint pair and hence lies in \(E(g)\) by the same source.
Finite intersections are trivial in the torsion-free case.

Each successive joining preserves quasiconvexity for the unused incidences.
More generally any initially quasiconvex vertex graph or subset stays quasiconvex by using the preceding intrinsic geodesics at each step.
The first sufficient condition permits adding one vertex at a time away from the root.
For the second, an unused incidence at a first-side vertex in a partial tree still has almost malnormal image in the group of the partial tree.
Indeed it fixes that vertex of the Bass–Serre tree and has finite intersection with each stabilizer of an incident edge by the family hypothesis.
If an element moves the vertex, the intersection with the conjugate fixes the intervening segment, so is finite.
For elements fixing the vertex use the hypothesis inside its own group.
This proves the second condition in any order.

### From the ordinary cover to complex ranks

The [ordinary-cover argument of C1356](Yin_C_A1356_v1.md#passage-to-the-ordinary-cover) uses only the graph of groups and its injective incidence maps.
The kernel of the map from \(J\) to the fundamental group of the underlying graph is a directed union of the groups of the finite subtrees of that cover.
Each such group acts as above.
The intersection of \(K\) with each inherits the action and has integral ranks by [C1165, part 1](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks).
The same holds for the intersection with the kernel by finite support and right cosets.
The quotient of \(K\) by this intersection is a subgroup of a free group.
It is locally indicable, so the [extension step in C399 v3](Yin_C_A0399_v3.md#conclusions) gives the result on \(K\).
Apply the [division-ring criterion in C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction) and then [C131](Yin_C_A0131_v1.md#statement) for the finite-rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-hyperbolic-amalgam)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:41 |
| status | open |
| reason | The geometric construction and the rank consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided almost malnormal amalgamation preserving quasiconvex orbits, the cyclic subgroups, iterative trees and the integer rank conclusions. |
| argument | [Argument](#argument) | Uniform overlap, matched geodesics, slim triangles about the median, intrinsic lengths and passage to the ordinary cover. |
| dependency | [CO19](../audits/literature/CO19/readme.md#yin) | Section 2 for the cyclic orbits and maximal subgroups, and Proposition 3.3 for the graph characterization. |
| dependency | [BH99](../audits/literature/BH99/readme.md#yin) | Stability of quasi-geodesic segments in III.H.1.7 for the matched orbit comparison. |
| dependency | [Bow14](../audits/literature/Bow14/readme.md#yin) | Proposition 3.1 including the Hausdorff estimate for connected subgraphs. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Bass–Serre normal forms and the division-ring criterion. |
| dependency | [C1356](Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Identification of the kernel on the ordinary covering tree. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 on torsion-free groups acting freely on the vertices of the constructed graphs. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Integer rank transfer under a free quotient. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The division-closure test for finitely generated groups. |

### Decision reviewed-hyperbolic-amalgam

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:46 |
| status | proved |
| reason | I accept the proof after R1367 checked the uniform orbit estimates, the two median cases, the preservation of quasiconvexity through attachments and the passage to the rank and division conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided almost malnormal amalgamation preserving quasiconvex orbits, the cyclic subgroups, iterative trees and the integer rank conclusions. |
| argument | [Argument](#argument) | Uniform overlap, matched geodesics, slim triangles about the median, intrinsic lengths and passage to the ordinary cover. |
| dependency | [CO19](../audits/literature/CO19/readme.md#yin) | Section 2 for the cyclic orbits and maximal subgroups, and Proposition 3.3 for the graph characterization. |
| dependency | [BH99](../audits/literature/BH99/readme.md#yin) | Stability of quasi-geodesic segments in III.H.1.7 for the matched orbit comparison. |
| dependency | [Bow14](../audits/literature/Bow14/readme.md#yin) | Proposition 3.1 including the Hausdorff estimate for connected subgraphs. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Bass–Serre normal forms and the division-ring criterion. |
| dependency | [C1356](Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Identification of the kernel on the ordinary covering tree. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 on torsion-free groups acting freely on the vertices of the constructed graphs. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Integer rank transfer under a free quotient. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The division-closure test for finitely generated groups. |
| review | [R1367](../audits/reviews/Yin_R_A1367_v1.md#finding) | Independent inspection of the full statement and argument, including the geometric sources and the invoked rank and tree interfaces. |
