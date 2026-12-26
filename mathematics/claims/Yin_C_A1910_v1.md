---
author: Yin
---

# Matrix kernels and logarithms on all triangles of a graph of degree at most twenty-four

The three edges of each triangle of a simple graph give one column of its boundary matrix.
If each edge belongs to at most two triangles, the nullity on a torsion-free group is integral, the kernel projection has group-ring entries and the untwisted matrix has nonnegative omitted logarithm.
Allowing **three** triangles at an edge suffices for arbitrary matrix tests, even keeping the original group.
In particular three is the first possible bound for logarithmic divergence when torsion is allowed.

I obtained the construction on 26 December 2026 UTC for Yin's [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For comparison, [Lück, Lemma 10.5, proof of (2) implying (3)](../literature/pdf/Luc02--book-manuscript.pdf#page=386) realizes the kernel dimension of a rational group-ring matrix by a top cellular boundary in dimension at least three, after clearing denominators.
I checked the construction in the [retained manuscript](../audits/literature/Luc02/readme.md#yin-edition), printed pages 373–374, on 26 December 2026 UTC for attribution only.
Here the graph itself determines all the faces, and explicit operations on the boundary matrix keep track of the positive singular values and the actual kernel projection.

## Statement

Let \(G\) be a countable discrete group.
Use free right \(G\)-sets with finitely many orbits for vertices, edges and triangles.
Use one orientation per edge and per triangle, preserved by translation.
Identify the corresponding Hilbert spaces with finite sums of \(\ell^2(G)\) by orbit representatives, and act on the left by group-ring matrices.
All traces \(\mathrm t\) are summed on the orbit representatives.
Use \(\nu\) for the kernel trace, \(b_X(u)=\mathrm t\mathbf1_{(0,u]}(|X|)\), \(\mathcal P\) for the logarithmic integral off zero and \(D_G\) for the division closure of \(\mathbb CG\) in the affiliated algebra.

Use simple undirected graphs with a right action as above.
Allow unit complex numbers \(\omega_{vw}\) on directed traversals, constant on translation orbits, with \(\omega_{wv}=\omega_{vw}^{-1}\).
Require their product to be one around every triangle.
The ordinary case has all numbers one.
The edge boundary of the chosen orientation \(v\to w\) is \(\omega_{vw}\delta_w-\delta_v\).
In reverse traversal use \(-\omega_{vw}^{-1}\) times the chosen edge vector.
A path starting with coefficient one gives a chain by using each traversed edge vector times the product of the preceding weights.
Its boundary is the final vertex times the total product minus the initial vertex.
Use as columns of \(B\) the resulting chains of **all** triangles, starting from a chosen vertex of each oriented triangle equivariantly.
Multiplication of a whole column by a phase is harmless and will be allowed.
Write \(L=B B^*\), with support projection \(\pi_L\) on the edge space.

### Allowing three triangles per edge

Given a finite matrix \(X\) over \(\mathbb CG\) there is such a graph with vertex degree at most \(24\) and at most three triangles on each edge.
The cliques have at most three vertices.
With \(z\) the number of zero columns of \(X\) and \(a_0\) a nonnegative integer specified by the construction, we have
\[
   \begin{aligned}
           \nu(B)&=\nu(X)-z,\qquad
           \mathrm t(\pi_L)=\operatorname{rk}X+a_0,\\
           \pi_L\in M_{\rm edges}(D_G)
                &\quad\Longleftrightarrow\quad
                   p_{\ker B}\in M_{\rm triangles}(D_G)
                 \quad\Longleftrightarrow\quad
                   p_{\ker X}\text{ has entries in }D_G .           \tag{1}
   \end{aligned}
\]
The subscripts on matrix algebras count orbits.
For some \(C\ge1\) and \(0<u<1/C\),
\[
                  b_X(u/C)\le b_B(u)\le b_X(Cu),\qquad
                  b_L(u^2)=b_B(u).                                  \tag{2}
\]
For integral \(X\) we use only ordinary triangles.
For given bounds on the two matrix sizes and the sum of absolute integral coefficients there are computable bounds on \(C\), on all the orbit counts and on the total coefficient sum of \(B\).
If \(X\) is already a signed sum of group terms with at most three per row and per column, then \(C\) is absolute and the orbit counts are at most a constant times the sum of the two matrix sizes.

Thus on a fixed torsion-free \(G\) the integer-rank assertion in A0001 is equivalent to integrality of \(\mathrm t(\pi_L)\) on these graphs with weights.
For the universal assertion over torsion-free groups one can even use just ordinary graphs by the [direct power argument of C779](Yin_C_A0779_v1.md#a-single-direct-power).
On a fixed finitely generated torsion-free \(G\), complete deletion in A0003 is equivalent to the test on \(\pi_L\) with weights by [C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors).
Both questions of A0006 are equivalent to their counterparts on the ordinary \(L\), in the respective classes of groups.
For the uniform question one uses bounds on orbit counts.
Indeed the matrices \(L\) then have bounded coefficient sum and the group does not change.

### At most two triangles per edge

With this smaller bound, for every torsion-free \(G\) and all the allowed weights the nullity of \(B\) is integral and its kernel projection has group-ring entries.
Consequently \(\pi_L\) has entries in \(D_G\).
In the ordinary case on **any** \(G\),
\[
                  \mathcal P(B)\ge0,\qquad
                       b_B(u)\le4N u ,                               \tag{3}
\]
where \(N\) is the number of triangle orbits.
In contrast there is an ordinary example with the bound three, on a finitely presented group whose finite subgroups are elementary abelian of exponent dividing two, with \(B\) injective and
\[
                      b_B(e^{-v})\ge c v^{-1+10^{-10}}
\]
for some \(c>0\) and all large \(v\).
In particular \(\mathcal P(L)=-\infty\), allowing for the kernel of \(L\).
This example uses a group with torsion.

## Argument

### Elementary changes of the matrix

Multiplication on either side by a square group-ring matrix with group-ring inverse preserves rank, and changes positive singular thresholds by at most fixed factors.
For detail, if \(Y=S X T\) with both factors invertible, send the whole spectral space of \(|X|\) for \([0,u]\) by \(T^{-1}\).
On its image the norm of \(Y\) is at most \(\|S\|\|T\|u\) times the input norm.
Projection to the corresponding closed spectral interval of \(|Y|\) is injective there.
Use polar decomposition for the trace comparison and subtract the equal kernel traces.
The other direction follows using the inverses.

For any rectangular group-ring matrix \(A\), the range projection has entries in \(D_G\) if and only if the kernel projection does.
One direction uses
\[
                     A(A^*A+p_{\ker A})^{-1}A^*
\]
for the range projection, by [C132](Yin_C_A0132_v1.md#argument) and matrix inverse closure.
For the reverse use the same formula on \(A^*\) with the complement of the given range projection.
For a projection \(P\) over \(D_G\), the projection onto \(T^{-1}\operatorname{ran}P\) also has entries in \(D_G\).
Apply this range formula to \(T^{-1}P\), whose kernel projection is \(1-P\).
The same reasoning with \(T\) gives the converse.
This proves invariance of the kernel test under the indicated changes.
Appending identities, zero rows or zero columns has just the evident direct-sum effect.
Finally polar decomposition gives the second equality in (2) and \(\mathcal P(L)=2\mathcal P(B)\).

### Making the rows and columns short

Discard the zero columns, recording \(z\).
For an integral matrix expand coefficients into signed terms with multiplicity.
For a general complex matrix first divide by a common positive number bounding all coefficient moduli and at least one.
Express each nonzero coefficient after division as the sum of two unit phases, possible by symmetry around its argument.
Thus the entries are sums of group letters with coefficients of modulus one.

Use the [copy and addition equations of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column).
For clarity, split each input used \(l\) times into a chain of \(l\) copies, the first being the original input, with adjacent copies required to agree.
Use each of the \(l\) positions just once in the old rows.
Replace any sum of more than three terms by successive partial sums, appending their defining equations so that every row has at most three terms.
Each original or copied input occurs in at most two copy requirements and its one use.
Each new partial sum occurs in its defining equation and one subsequent use.
There are no unused columns.
The auxiliary equations have unit triangular pivots in construction order and elimination recovers the scaled matrix with zero columns discarded.
Thus the resulting matrix \(A\) differs from this input with an identity of some size \(a_1\) appended by invertible group-ring changes of rows and columns.
For a real signed input already obeying the term bounds, skip the splitting and use \(a_1=0\).

In the integral case with \(l_{\rm tot}\) signed terms there are at most \(2l_{\rm tot}\) auxiliary variables and no coefficients other than signs on the individual terms.
All elimination factors and inverses have computable norm bounds.
For example one may perform the same substitutions on formal words, counting the absolute coefficients before any collections and taking the product of the norm bounds on the elementary factors.
No word problem is needed.

### A closed walk per column

For every row \(i\) of \(A\) and \(h\in G\) take a separate four-cycle \(C_{i,h}\), with its vertices numbered from zero through three, and orient it cyclically.
An occurrence of the term \(c g\) in row \(i\), column \(j\) uses the cycle \(C_{i,gh}\) for the column at \(h\).
Here and below translation on the right changes \(h\) to \(h h'\).
All cycle edges have weight one.
Choose a separate attachment vertex number for each occurrence in a given row.
This is possible since there are at most three occurrences even before combining equal terms.

Fix a column with \(l=2\) or \(3\) occurrences and a translate \(h\).
Introduce a vertex \(b_{j,h}\) and for each of the \(l\) occurrences join it to the indicated attachment vertex by a path of length two with its own new intermediate vertex.
In the ordinary case assign weight one to every edge and traverse the cycle in the direction given by the sign of the occurrence.
For complex weights traverse the cycle in its positive direction and assign the two outward edges weights \(c,1\) in order.
Take the walk from \(b_{j,h}\) along this path, once around the cycle and back by the reverse path.
Its total weight is one and its chain is \(c\) times the oriented cycle.
Indeed the reverse traversal cancels both path edges with their transported coefficients.
Concatenate these walks in the chosen order of the \(l\) occurrences.
For a column with \(l=1\) use the indicated four-cycle alone.
Here a phase or sign of the whole column can be restored by column scaling.

The resulting walk for each column has length \(s_j=8l\) when \(l\ge2\) and \(s_j=4\) for \(l=1\).
Write it as \(v_0,\ldots,v_{s_j}=v_0\).
It has no adjacent equal vertices or immediate reversals, including across the cyclic join, since consecutive paths at \(b_{j,h}\) have distinct intermediate vertices.
The term paths in different translates are separate even when their cycles coincide.
Each row occurrence reaches any particular translate of its row cycle exactly once as \(h\) varies.
The graph so far is simple and triangle-free.
In fact the four-cycles are disjoint, and the two neighbors of a new intermediate vertex are not joined.
The vertices \(b_{j,h}\) are adjacent only to these intermediate vertices.

### Filling the walk without extra triangles

For each individual walk use a disjoint ring of new vertices \(u_i\), \(i\) modulo \(s_j\), and a new center \(w\).
Add the edges of the ring, the spokes from \(w\) and the two edges from \(u_i\) to \(v_i,v_{i+1}\) for every \(i\).
The triangles are exactly
\[
          (u_i,v_i,v_{i+1}),\qquad (u_i,u_{i+1},v_{i+1}),
                     \qquad (w,u_i,u_{i+1}).                        \tag{4}
\]
Indeed \(w\) sees only the ring, of length at least four.
A triangle with two ring vertices and a vertex of the earlier graph needs consecutive ring vertices.
Their only common old neighbor is \(v_{i+1}\), since \(v_i\ne v_{i+2}\).
A triangle with one ring vertex and two old vertices has to use its indicated two old neighbors.
Different rings have no edges between them.
These descriptions also exclude a clique of four.

Each new edge belongs to exactly two triangles.
A path edge of the earlier graph is used twice, and a cycle edge is used once per term in its row, at most three times.
All these uses give the actual incident triangles by (4).
The degrees of the new vertices are at most \(24\) at the center and five on the ring.
An old vertex gains two edges for each cyclic visit.
A column vertex has at most three previous edges and three visits, and a path intermediate vertex has two previous edges and two visits.
Each cycle vertex has its two cycle edges and at most one path edge.
It has at most three visits from the row occurrences, with at most one extra visit where a path joins the cycle.
Thus its degree is at most eleven.
The construction is equivariant, with finitely many orbits, and no new stabilizers.
For instance all edges and triangles meeting a ring preserve their ring label under any stabilizing element, and cycle edges have their own row and translate labels.
Orientations can therefore be chosen equivariantly.

To extend the weights, let \(a_i\) be the transported coefficient on arriving at the \(i\)-th occurrence \(v_i\) in the walk, with \(a_0=a_{s_j}=1\) in this paragraph.
Use the value one at every ring vertex and the center.
On each new edge use the ratio of terminal to initial values, using \(a_i\) at that occurrence of the old vertex.
Each such incidence is specified by its position on the ring, so repeated visits to an old vertex do not give conflicting prescriptions.
The ratio along each traversed old edge is already its prescribed weight.
This gives product one on each triangle in (4).

Orient the triangles coherently on the disk before identifying repeated boundary edges, with outer orientation that of the walk.
Use the transported coefficient of the starting vertex as the overall phase of each column.
On an internal edge the two incident columns have opposite entries of modulus one.
On the outer edges the sum of the columns gives exactly the walk chain.
These assertions follow from the ratio rule, since a reversed oriented edge with transported coefficient at its terminal vertex contributes minus the coefficient at the original initial vertex.
All weights and phases in this step are one for ordinary inputs.

### Eliminating the disks

In each disk there are \(3s_j\) triangle variables.
Each internal edge row is a difference of two incident variables up to a single unit phase.
The graph of triangles joined across internal edges is connected.
The triangles at \(w\) are cyclically connected, each middle triangle in (4) meets one of them across its ring edge, and every outer triangle meets a middle one.
Take a spanning tree and use the root value and the differences along its edges as new variables.
This is an invertible change, the inverse being summation along paths.
With the internal rows of the tree as identity pivots up to phases, clear all differences from all other rows.
The other internal rows become zero.
On the remaining variable, constant across the entire disk, the old edge rows give exactly the column of its walk chain.
This is an identity of matrices over the group ring because the construction and the choices of trees and lifts of internal edges are made per orbit.
Thus the path rows vanish and all four oriented rows of each cycle give the same row of \(A\), up to the already allowed column scalings.
Subtract one of these rows from the other three.

Consequently \(B\) differs by the indicated invertible changes from the input matrix with the zero columns discarded, an identity appended of size
\[
                           a_0=a_1+\sum_j(3s_j-1)
\]
and extra zero rows.
The sum uses the columns of \(A\) once per orbit.
This proves (1).
Each disk has at most \(72\) faces and at most \(24\) boundary positions.
The internal changes have absolute norm bounds in both directions by the direct sum over disks.
The simultaneous clearing of the differences from the old rows also has an absolute bound since each old row sees at most three occurrences and each disk has bounded size.
In detail the clearing is a shear, with its off-diagonal matrix obtained from the old boundary rows after the tree change and unit pivot scalings.
Before this change absolute row sums are at most three and absolute column sums at most three, giving operator norm at most three by Cauchy–Schwarz.
The remaining row subtractions are on groups of four.
Together with the input reduction this gives (2) with the claimed dependence.
Indeed for thresholds below one the appended identity contributes no mass.
The counts follow from at most four original cycle vertices per row, at most four path and column vertices per column and at most twenty-five new vertices per disk.
The total coefficient sum of \(B\) is at most three times the number of faces modulo \(G\).

This proves the assertions on the original tests.
For the determinant comparison in detail, the negative contribution of singular values below one is
\(\int_0^1 b_X(u)\,du/u\).
Inequalities (2) compare these integrals in both directions up to the bounded initial ranges of logarithmic length at most \(2\log C\), with masses bounded by the numbers of input columns.
The positive contributions to \(\mathcal P\) are uniformly bounded at bounded size and coefficient sum.
This gives both finiteness and the uniform transfer, using \(L\) to have a square integral matrix in the ordinary case.

### The bound two and its failure at three

Suppose now that each edge belongs to at most two triangles.
With ordinary weights each row of \(B\) has at most two signed terms, so [C1881 (1)](Yin_C_A1881_v1.md#statement) gives (3) directly.
For allowed unit phases consider the equations on the graph of triangles joined at a shared edge.
An edge belonging to a single triangle forces its value to vanish.
A shared edge prescribes one value from the other by a scalar of modulus one.
On an infinite connected component any square summable solution therefore vanishes.
A finite component gives at most one dimension, according to consistency and the absence of a forced zero.
Its stabilizer is finite by freeness on triangles and hence trivial on a torsion-free group.
There are finitely many orbits of components, so each contributing orbit supplies a single translated finite unit vector on disjoint supports.
The projections of these orbits have group-ring entries and trace one each, as seen by summing their squared coordinates.
The range assertion follows from the kernel test already proved.

Finally use the positive injective scalar of [C1114 (1)](Yin_C_A1114_v1.md#statement) as \(X\).
There is no zero column and the construction keeps \(B\) injective.
The fixed threshold change in (2) amounts to a constant translation in \(v\), preserving the lower bound with a possibly smaller \(c\).
Thus the bound three admits the stated divergence, on the very same group.

## Current assessment

[Selected decision](#decision-reviewed-all-triangles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:19 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The graph, rank and projection transfer, singular comparison, quantitative complexity, the smaller degree bound and its sharpness for divergence. |
| argument | [Argument](#argument) | Sparsification, twists, the complete list of triangles, elimination and both norm bounds, applications and small incidence degree. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inverse closure and the relation between range and kernel projections. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The complete deletion test by rationality of all group-ring matrix kernel projections. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The preliminary copy and addition construction with at most three signed terms per row and column. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Reduction from the universal complex rank assertion to integral tests on direct powers of torsion-free groups. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | The sign and spectral count for signed rows with at most two terms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The unconditional injective input, its tail (1) and the finite subgroups of its ambient finitely presented group. |

### Decision reviewed-all-triangles

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:24 |
| status | proved |
| reason | I accept (1)–(3) after R1875 checked the graph, all faces including repeated boundary visits, the norm bounds and the direct and reverse implications. The bound two controls ordinary determinants even with torsion. Divergence at three is established with torsion, and the general torsion-free question remains. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The graph, rank and projection transfer, singular comparison, quantitative complexity, the smaller degree bound and its sharpness for divergence. |
| argument | [Argument](#argument) | Sparsification, twists, the complete list of triangles, elimination and both norm bounds, applications and small incidence degree. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inverse closure and the relation between range and kernel projections. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The complete deletion test by rationality of all group-ring matrix kernel projections. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The preliminary copy and addition construction with at most three signed terms per row and column. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Reduction from the universal complex rank assertion to integral tests on direct powers of torsion-free groups. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | The sign and spectral count for signed rows with at most two terms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The unconditional injective input, its tail (1) and the finite subgroups of its ambient finitely presented group. |
| review | [R1875](../audits/reviews/Yin_R_A1875_v1.md#finding) | Independent review of the construction and all reductions, including a direct check of the required torsion-free case of C779. |
