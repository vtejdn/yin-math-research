---
author: Yin
---
# Exact unbounded displacement for eight indispensable generators of a fixed torsion-free group

Even eight indispensable generators satisfying a fixed list of short relations of full exponent rank can require arbitrarily large displacements in the tree estimate of [C1351](Yin_C_A1351_v1.md#displacements-and-coefficients).
We obtain the exact minimum over every finite number of factors and arbitrary finite stabilizer indices.
One example is finitely presented and uses three trees for attainment.
Another attains the same minimum on one tree.

I developed this result for Yin on 24 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
A delegated investigation supplied the Higman group argument and the augmentation ideal construction.
I added the finitely presented construction using three commuting factors.
For the underlying splitting compare [Fisher, Gardam and Sánchez-Peralta, Theorem 4.6, pp. 9–10](../literature/pdf/FGS26.pdf#page=9).
We give the needed group calculations here.

## Statement

### Markings

For a group \(K\) and a finite list \(U\) of elements, take the infimum
\[
           d_K(U)=\inf_{X,p}\ \max_{s\in U}\operatorname{dist}(p,sp)
\]
over actions by simplicial isomorphisms and permutations of the factors of a finite product \(X\) of simplicial trees, with \(p\) a tuple of vertices and the sum distance.
Require that each vertex tuple stabilizer have a locally indicable subgroup of finite index.
The indices and number of factors can vary without bound.
A group is locally indicable if each nontrivial finitely generated subgroup maps onto \(\mathbb Z\).

Let
\[
 H=\langle a,b,c,d\mid a^{-1}ba=b^2,\ b^{-1}cb=c^2,\
                           c^{-1}dc=d^2,\ d^{-1}ad=a^2\rangle,\qquad
 S=(a,b,c,d),\qquad t=abcd .
\]
For \(n\ge1\) set \(q_s=t^nst^{-n}\), \(s\in S\).
Use the following three fixed groups and their lists, first the \(x\)'s and then the \(y\)'s.
Here \(I=\ker(\mathbb ZH\to\mathbb Z)\) is the additive augmentation ideal with the left translation action and \(e_g\) denotes a basis element of \(\mathbb ZH\).

| \(K\) | \(x_s\) | \(y_s\) |
| --- | --- | --- |
| \(H\) | \(s\) | \(q_s\) |
| \(H^3\) | \((s,s,1)\) | \((q_s,1,s)\) |
| \(I\rtimes H\) | \((0,s)\) | \((e_1-e_{q_s},q_s)\) |

Each group is torsion-free and has no nontrivial finite quotient.
Each list \(U_n\) generates the group, with all eight generators indispensable in the last two rows.
Each block of four satisfies the four displayed relators of length five.
Together these eight relators have exponent matrix of rank eight.
For all three rows
\[
                          d_K(U_n)=2n+2 .                              \tag{1}
\]
The infimum is attained with locally indicable stabilizers, on one tree in the first and third rows and on three trees in the second.
The first two groups are finitely presented.

In particular, for a scalar entry with terms at the identity and the eight indicated positions, allowing separate input and output points still requires \(D\ge n+1\) in [C1351 (1)](Yin_C_A1351_v1.md#displacements-and-coefficients).
Thus detecting subgroups with finite abelianization on a bounded ball as in [C1592](Yin_C_A1592_v1.md#a-uniform-list) does not give a displacement bound even for these groups.
This obstruction concerns the geometric hypothesis.
It gives no divergence of logarithmic integrals.

## Argument

### Group calculations

In \(BS(x,y)=\langle x,y\mid x^{-1}yx=y^2\rangle\) the conjugates \(x^j y x^{-j}\), \(j\ge0\), generate an ascending union of cyclic groups, with each generator the square of the next.
They have infinite order, as seen by \(y\) translating the real line by one and \(x\) scaling by \(1/2\).
The union is normal with quotient infinite cyclic.
In particular these groups are locally indicable, using closure under extensions by projecting a finitely generated subgroup to the quotient.

Use the [amalgam normal form of C377 v3](Yin_C_A0377_v3.md#normal-form-source) and the [tree and stabilizer descriptions of C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
For three consecutive letters the group on the first two consecutive relations is
\[
                    V(x,y,z)=BS(x,y)*_{\langle y\rangle}BS(y,z).
\]
The end letters freely generate a free group of rank two by reduced words, and \(y\) is outside it.
Indeed in the left factor nonzero powers of \(x\) are outside the common cyclic subgroup by the cyclic quotient, and in the right factor nonzero powers of \(z\) are outside it by the same quotient and infinite order.
Killing \(z\) retracts \(V\) onto the left factor.
The kernel acts on the amalgam tree with trivial edge stabilizers and vertex stabilizers trivial or subgroups of the ascending union in the right factor.
It is locally indicable.
Indeed every nontrivial finitely generated subgroup of this kernel has a tree presentation with trivial edge groups.
It either maps nontrivially to the free group of its quotient graph or is a free product of its vertex stabilizers up to orbit representatives.
In the latter case each factor is a retract, and a nontrivial one is finitely generated and locally indicable.
This proves the assertion and then local indicability of \(V\).

The endpoint calculation gives
\[
                       H=V(a,b,c)*_{\langle a,c\rangle}V(c,d,a)
\]
by the presentation, with free edge group.
This proves torsion-freeness by the tree action since each finite cyclic subgroup fixes a vertex.
A finite orbit spans a finite tree and its center is fixed without inversions.
Also each of the four subgroups generated by three letters is proper, by the splitting and cyclic symmetry.

In a finite quotient every generator has odd order by conjugacy to its square.
If some generator has nontrivial order, take the least prime \(p\) dividing any generator order.
For a generator with order divisible by \(p\), the order of its predecessor must be divisible by the order of \(2\) modulo \(p\), which is greater than one and divides \(p-1\).
This is impossible.
In particular \(H\) has no proper finite index subgroup.
It is nontrivial and perfect by the presentation.

### The two sets of eight indispensable generators

The direct cube is torsion-free.
In \(H^3\) the commutators of the two blocks give elements supported in the first factor with values \([s,q_r]\), \(s,r\in S\).
Their normal closure in \(H\) contains \([H,H]\), since the two lists each generate \(H\) and commute across lists in the quotient by this closure.
The subgroup generated by the eight elements projects onto the first factor, so it contains that factor by conjugation and perfectness.
The other two factors then follow.
Projection to the second or third factor proves indispensability.

In the last row the two blocks are copies of \(H\), using the homomorphism \(h\mapsto(e_1-e_h,h)\) in the second.
Their differences give the translations \(e_1-e_{q_s}\).
All left translates of these generate \(I\) by telescoping along words in the \(q_s\) and their inverses.
The extension is torsion-free since both the module and quotient are.
If \(y_s\) is deleted, let \(J\) be generated by the other three \(q_r\) and map the module to \(\mathbb Z[H/J]\).
All remaining translations vanish there and the deleted one survives.
If \(x_s\) is deleted, use instead \(J\) generated by the other three original letters.
Now all remaining generators map into the graph subgroup \(\{(e_J-he_J,h):h\in H\}\), while \(x_s\) does not.
This proves indispensability.
For both constructions the group is generated by copies of \(H\), hence has no nontrivial finite quotient.
In each block the exponent rows are the negatives of the four unit vectors.

### The displacement in one factor

Every action under consideration fixes each factor and preserves its bipartition, since both permutation actions have finite image.
First take any action of \(H\) on a simplicial tree without inversions and without a global fixed vertex.
Each \(s\in S\) has a nonempty fixed subtree \(F_s\) since conjugacy to its square excludes positive translation length.
We use the [axis calculation of C424](Yin_C_A0424_v1.md#grouping-the-denominators) and the [projection calculation of C441](Yin_C_A0441_v1.md#from-elliptic-elements-to-vertex-stabilizers).
In particular the displacement of an elliptic element at a vertex is twice the distance to its fixed subtree.

For consecutive \(x,y\), one has \(x F_y\subset F_y\) by \(yx=xy^2\).
For \(p\in F_y\) the midpoint of \([p,xp]\) is fixed by \(x\) and lies in \(F_y\).
Some opposite pair must therefore have disjoint fixed subtrees.
Indeed for finitely many pairwise intersecting subtrees the farthest projection of a root onto them lies in all of them, by comparing the paths to pairwise intersections.

Use first the pair \(a,c\), with shortest connecting segment \([P,Q]\) of length \(m\ge1\) from \(F_a\) to \(F_c\) and midpoint \(r\).
Both \(b\) and \(d\) fix the whole segment, since their fixed subtrees meet both sets.
Thus \(ab\) fixes \(P\) and moves the incident edge toward \(Q\), and \(cd\) fixes \(Q\) and moves the incident edge toward \(P\).
The product \(t\) translates by \(2m\) with axis containing the segment.
Indeed the path from \(Q\) through \(P\) to \(ab Q=tQ\) has no backtracking, and the next translate continues without backtracking by the edge movement at \(Q\).
In the other case rotate the letters by one place and use \(bcda=a^{-1}ta\), with \(a\) fixing the connecting segment.

For every vertex \(w\),
\[
                       \max_{s\in S}d(w,sw)\ge 2d(w,r)+m .
\]
The path to the opposite fixed subtree on at least one side passes from \(w\) through \(r\) to the corresponding endpoint.
Applying this estimate at \(w\) and \(t^{-n}w\) gives
\[
  \max_{s\in S}\max\{d(w,sw),d(w,q_s w)\}
            \ge d(w,t^{-n}w)+m\ge(2n+1)m .
\]
All displacements are even, giving the lower bound \(2n+2\).

### Finding the factor

In every admissible action of \(H\), some factor has no fixed vertex.
Otherwise \(H\) would lie in a tuple stabilizer and hence be locally indicable, since it has no proper finite index subgroup.
The same reasoning applies to the first copy of \(H\) in \(H^3\).
On a factor without a fixed vertex for this copy, \(t\) has the axis just computed.
Each of the other copies commutes with it and hence preserves its axis and acts on it by translations.
Perfectness makes those translations trivial.
The joint fixed subtree of the other two copies is therefore nonempty and invariant under the first copy.
Nearest point projection to this subtree commutes with the whole action and decreases distances.
The calculation for \(H\) on this subtree gives the lower bound for the marked cube.

For \(I\rtimes H\), choose a factor without a global fixed vertex for the whole group, using the embedded \(H\).
If \(I\) contained a translation, its axis would be preserved by the whole group.
Indeed conjugate translations belong to the same abelian subgroup and have the same axis.
A perfect group acts trivially on an invariant simplicial line since the line isometry group is solvable.
If \(I\) consists of elliptic elements with no common fixed vertex, it preserves a unique end by the projection argument of [C441](Yin_C_A0441_v1.md#from-elliptic-elements-to-vertex-stabilizers).
Normality makes that end invariant under the whole group.
All eight generators are elliptic by the same square relations and hence fix tails of rays to this end, giving a common fixed vertex.
Both alternatives are impossible.
Project now to the nonempty fixed subtree of \(I\) and use the calculation for the quotient \(H\).

### Attainment

In the amalgam tree of \(H\), the fundamental edge is the shortest segment between \(F_b\) and \(F_d\).
Indeed each fixes its own endpoint and neither belongs to the edge group.
The preceding axis calculation gives \(m=1\), and its midpoint \(r\) lies on the axis of \(t\).
Choose a vertex \(w\) on \([r,t^n r]\) nearest the midpoint of this interval.
Both \(w\) and \(t^{-n}w\) are at distance at most \(n+1/2\) from \(r\).
Since every original letter fixes an endpoint, the displacements in the two blocks are at most \(2n+2\).
This proves attainment for \(H\) and by projection also for \(I\rtimes H\).
All vertex stabilizers are locally indicable, in the latter case by extension with the torsion-free abelian group \(I\).

Use three copies of this tree for the direct cube with componentwise action.
Take \(w\) for the first coordinate.
For \(z=w,t^{-n}w\), let \(p(z)\) be the farther endpoint of the fundamental edge from \(z\).
At that endpoint three original letters fix the vertex and the fourth moves it by two.
The fourth fixes the nearer endpoint, so it moves \(z\) by at most \(2(d(z,r)-1/2)\le2n\).
Thus the second and third coordinates \(p(w),p(t^{-n}w)\) add at most two precisely where there is room in the bound for the corresponding block.
Stabilizers are products of locally indicable groups.
Finally if the identity and all marked terms satisfy the bound \(D\) between two points, their displacements at the input point are at most \(2D\) by the triangle inequality.

## Current assessment

[Selected decision](#decision-reviewed-optimal-displacement)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:10 |
| status | open |
| reason | The generator tests, tree calculation and exact attainment await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three fixed torsion-free groups with exact optimal displacement, including a finitely presented example with eight indispensable generators. |
| argument | [Argument](#argument) | A translating product in every factor without a fixed point, projection to invariant subtrees and compatible choices in the three factors. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form at the stated source scope. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations and stabilizers. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Axis and translation length calculation. |
| dependency | [C441](Yin_C_A0441_v1.md#decision-reviewed-tree-geometry) | Midpoint and common end arguments for elliptic elements. |
| support | [FGS26](../literature/pdf/FGS26.pdf#page=9) | Splitting in the proof of Theorem 4.6 in the four-generator case. |
| support | [C1351](Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) | Displacement hypothesis tested here. |
| support | [C1592](Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | Bounded words generating subgroups with finite abelianization. |

### Decision reviewed-optimal-displacement

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:16 |
| status | proved |
| reason | I accept the proof. Projecting to a fixed subtree exposes the translating product in every eligible action. Choosing the other two vertices separately gives the same sharp value in the finitely presented cube. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three fixed torsion-free groups with exact optimal displacement, including a finitely presented example with eight indispensable generators. |
| argument | [Argument](#argument) | A translating product in every factor without a fixed point, projection to invariant subtrees and compatible choices in the three factors. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form at the stated source scope. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations and stabilizers. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Axis and translation length calculation. |
| dependency | [C441](Yin_C_A0441_v1.md#decision-reviewed-tree-geometry) | Midpoint and common end arguments for elliptic elements. |
| support | [FGS26](../literature/pdf/FGS26.pdf#page=9) | Splitting in the proof of Theorem 4.6 in the four-generator case. |
| support | [C1351](Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) | Displacement hypothesis tested here. |
| support | [C1592](Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | Bounded words generating subgroups with finite abelianization. |
| review | [R1561](../audits/reviews/Yin_R_A1561_v1.md#finding) | Independent inspection of both constructions with indispensable markings, the common lower bound and exact attainment in all three groups. |
