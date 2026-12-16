---
author: Yin
---

# Transporting one direction through an unequal pair table

For [A0002](../tasks/Yin_T_A0002_v2.md#contract) take the unequal sizes at spectral equality in [C819](Yin_C_A0819_v1.md#statement).
There are missing column edges, so the two complete families of cliques in [C817](Yin_C_A0817_v1.md#statement) are unavailable.
We restrict both families to one transported direction.
When no column part repeats a direction, the resulting graph has finite components.
Torsion-freeness then lets us label the vertices of each component by distinct directions.
This gives stronger restrictions than counting the cliques alone.

## Statement

Assume the normalized inclusion-minimal zero product of [C819](Yin_C_A0819_v1.md#statement) in a torsion-free amenable group.
In particular every product occurs twice, \(\mu_A+\mu_B=0\), \(m<n\), and every two distinct rows occur together on mates.
Use the row and column labels \(a_i,b_j\), their coefficients \(c_i,d_j\), the supporting group \(H\), the unit directions \(X_i,P_i,Y_j,D_j\) in \(\Omega\), and the permutation action \(\rho\) of \(H\) on \(\Omega\).
Write
\[
                       t=n-m,\qquad k=n/t,\qquad m=(k-1)t .
\]
There are \(k\) column parts of size \(t\).

If the directions \(D_j\) are distinct within each part, then
\[
                     k=3,\qquad 3\mid t,\qquad t\ge6.                          \tag{1}
\]
There are \(t\) directions, and the four lists are uniform with respective multiplicities \(2,2,3,3\).
The colors \(s\in\Omega\) used for \(P_i,Y_j\) split into triples.
For each triple there are three \(X\) values whose row pairs use respectively the three edges of the triple as their \(P\) values.
There are three \(D\) values whose columns each use all three \(Y\) values of the triple.
These statements partition the \(X\) and \(D\) values as well, without asserting that their partitions agree with the first one.

Consequently \(t=2,3\) are impossible without any extra condition on the directions.
For \(t=4\), some part has a repetition, and for \(k\ge4\) the directions then take only two opposite values.
In this last case a nonzero zero divisor on at most \(n/2<m\) labels follows as in C819.
There is no assumption of a globally smallest support in (1) or in the exclusions of \(t=2,3\).

## Argument

### Counting in a fixed direction

Write \(U_i=\rho(a_i), V_j=\rho(b_j)\).
For mates \((i,j),(h,l)\), [C801, (1)–(2)](Yin_C_A0801_v1.md#statement) gives
\[
    U_i P_i=X_i,\qquad U_iY_j=X_h,\qquad V_jD_j=Y_j,\qquad V_jD_l=P_i .
\]
Thus
\[
                 X_i=X_h\ \Longleftrightarrow\ P_i=Y_j\
                          \Longleftrightarrow\ D_j=D_l.                        \tag{2}
\]
Each \(X\) occurs at least twice, \(X,Y\) exhaust \(\Omega\), and the group acts transitively there by [C819](Yin_C_A0819_v1.md#obtaining-a-finite-transitive-action).
Every pair of columns in different parts occurs exactly once, with no mates inside a part, by [C818](Yin_C_A0818_v1.md#statement).

Assume from now until the final paragraph that every part has distinct \(D\) values.
For \(s\in\Omega\) write \(x_s,p_s,y_s,d(s)\) for its four multiplicities in \(X,P,Y,D\), respectively.
In particular \(d(s)\le k\).
The permutation counts of [C819, (3)](Yin_C_A0819_v1.md#the-maximum-after-a-deletion) give for \(j\) in part \(c\)
\[
          p_{V_j s}=d(s)-\mathbf 1_{\{s\text{ occurs in part }c\}},
                    \qquad p_{Y_j}=d(D_j)-1.                                  \tag{3}
\]
Here occurrence in a part refers to \(D\).
In particular \(p_s\le k-1\) since \(Y\) exhausts \(\Omega\).
Put \(r_{ih}=nR_A(i,h)\), the number of cells in row \(i\) mated to row \(h\).
For every \(i,z\) we have
\[
                             y_{U_i^{-1}z}=\sum_{h:X_h=z}r_{ih}.                \tag{4}
\]
Also \(p_{P_i}=p_{P_h}\) whenever \(X_i=X_h\), by completeness and (2)–(3) at a mate of these rows.

Fix \(\xi\in\Omega\).
At vertex \(u\in H\) put \(s(u)=\rho(u)^{-1}\xi\).
Use the following sets through \(u\) as cliques in an undirected graph on \(H\).
\[
 \begin{split}
       R_i(u)&=\{u a_i^{-1}a_h:X_h=X_i\}\qquad(P_i=s(u)),\\
       Q_j(u)&=\{u b_j b_l^{-1}:D_l=D_j\}\qquad(Y_j=s(u)).
 \end{split}
\]
At \(v=u a_i^{-1}a_h\) in the first clique we have \(s(v)=P_h\) and \(R_h(v)=R_i(u)\).
The same holds with \(Y_l\) and \(Q_l\) for the second family.
Thus these lists at \(u\) include all incident cliques of the respective types.
Each row edge is also a column edge by completeness and (2).
Each column edge is a row edge since equal \(D\) values at distinct labels occur in different parts.
For a fixed \(Q_j(u)\), its vertices other than \(u\) are in bijection with the indices \(i\) for the row cliques at \(u\).
Indeed column \(j\) meets each other column outside its part exactly once, and (2) selects precisely the indicated rows.
The intersection point for an index \(i\), apart from \(u\), is the mate vertex
\[
                       u a_i^{-1}a_h=u b_j b_l^{-1}.
\]
There cannot be another intersection point since the product at \((i,j)\) occurs just twice.

In a component use distances from any base vertex.
Let \(I(u)\) be the set of row indices at \(u\) whose cliques contain some vertex of the preceding sphere, empty at the base.
Along an edge \(u,v\) going from distance \(r\) to \(r+1\) take a common column clique.
Every vertex in it has distance \(r\) or \(r+1\).
Its vertices specified by \(I(u)\) through the bijection have distance \(r\), since their row cliques contain a point at distance \(r-1\).
They are distinct from \(u\).
At \(v\) all these vertices and \(u\) itself correspond to distinct indices in \(I(v)\).
Thus \(|I(v)|\ge |I(u)|+1\).
The graph has bounded degree and the distances are bounded by \(m\), so every component is finite.

The map \(u\mapsto s(u)\) is injective on each component.
If \(s(u)=s(v)\), left translation by \(vu^{-1}\) preserves the graph since it fixes \(\xi\) under \(\rho\).
If also \(u,v\) lie in the same component it permutes this finite component.
A positive power then fixes \(u\), so \(vu^{-1}=1\) by torsion-freeness.

### The induced graph on colors

Make a graph on \(\Omega\) joining \(P_i,P_h\) for distinct rows of one \(X\) value.
Equivalently use \(Y_j,Y_l\) for distinct columns of one \(D\) value.
There are no loops by the injectivity just proved, applied at a vertex with the prescribed color.
Every edge at a color lifts at any vertex of that color, by the formulas for the cliques.
Thus each component of the graph on \(H\) maps bijectively onto its component of colors, by lifting paths.
One can realize any initial color by starting at \(1\) and choosing \(\xi\) equal to it.

Each edge comes from just **one** unordered row pair.
Indeed lift two proposed pairs at the same vertex, orienting them by the given colors.
The endpoints agree by injectivity, so the row differences are equal.
A column pair realizing the first difference would then realize the second as well, contrary to multiplicity one between the two columns.
This argument uses the actual group equation \(a_i^{-1}a_h=b_j b_l^{-1}\).
In particular every edge has the same \(p\) value at both ends and, with \(v_r=\#\{s:p_s=r\}\), for \(p_s=r>0\) one has
\[
            r\le\deg(s)=\sum_{i:P_i=s}(x_{X_i}-1)\le v_r-1.                    \tag{5}
\]
The lower bound uses the repetition of every \(X\) value.

A further consequence will be useful.
For a component choose the unique vertices \(u_s\) in one lift.
Whenever the columns of a given \(D\) value \(d\) use that component, there is a single \(q_d\in H\) such that
\[
                               b_j=u_{Y_j}^{-1}q_d\qquad(D_j=d).                 \tag{6}
\]
Indeed \(u_{Y_j} b_j b_l^{-1}=u_{Y_l}\) by path lifting.
If two values use exactly the same set of colors, their \(q_d\)'s are distinct by distinctness of the column labels.

### The cases other than four column parts

Let \(v=|\Omega|\).
Since \(m=\sum_s x_s=\sum_s p_s\) with \(x_s\ge2\) and \(p_s\le k-1\), we have \(k\ge3\).
For \(k\ge5\), [C818, (3)](Yin_C_A0818_v1.md#statement) gives \(k\le6\) and \(t\le4\).
By [C819, part 1](Yin_C_A0819_v1.md#statement) since \(k\ge t\), \(v=t\) and \(p_s=k-1\) for every \(s\).
This contradicts (5).

If \(k=3\), necessarily \(x_s=p_s=2\) for every \(s\), so \(v=t\).
Each column part lists all directions, and \(d(s)=3\) for all \(s\).
Now (5) gives degree two everywhere, and the three distinct \(Y\) values for a fixed \(D\) form a triangle.
Since \(Y\) exhausts \(\Omega\), the components are triangles.
For every row \(i\), (4) with \(z=X_i\) gives \(y_{P_i}\le3\) by the bound \(r_{ih}\le 2n/m=3\) from the [Gram matrix of C818](Yin_C_A0818_v1.md#multiplicities-and-the-graph-of-the-double-edges).
Thus \(y_s=3\) throughout by summation.
Each triangle has the three row pairs and three column triples asserted in the statement, by unique row edges and counting the nine column labels on it.
In particular \(3\mid t\).

Suppose \(t=3\).
There is only one triangle, so by (6) the column labels are exactly \(u_s^{-1} q_d\) for all nine choices of \(s,d\).
Fix distinct \(X\) values \(x,z\).
Form four row labels by taking, for each row \(i\) with \(X_i=x\) or \(X_i=z\),
\[
                   a_i u_{s_i}^{-1},\qquad
                   s_i=\begin{cases}U_i^{-1}z&X_i=x,\\ U_i^{-1}x&X_i=z.\end{cases}
\]
Use the three \(q_d\) as column labels.
In the original table these twelve cells are exactly those whose row and mate row have the unordered pair of \(X\) values \(\{x,z\}\), by (4) and its defining mate formula.
Hence the set of cells is closed under mating.
Mates switch between the two \(X\) values and have **different** \(D\) values by (2).
The four new row labels must be distinct, since equality of two would give two equal products at the same \(d\).
Thus we have a four-by-three table of pair fibers, with mates across the two pairs of rows.

Each row has only two possible mate rows, so two of its cells meet the same other row.
For the quotient \(g\ne1\) of these row labels, in the order giving \(q_d=gq_{d'}\), left multiplication by \(g\) carries two distinct elements of the three-element column set into that set.
It has infinite order, so the two arrows form a path, since there are no directed cycles and every indegree and outdegree is at most one.
Consequently the column set is \(\{q,gq,g^2 q\}\).
In any occupied left coset of \(\langle g\rangle\) on the row side, fix a representative and take the row with largest exponent.
Its product with \(g^2q\) occurs just once, a contradiction.
This proves the remaining restriction in (1) for \(k=3\).

### Four column parts

Now \(k=4\), so \(t\le9\) and \(r_{ih}\in\{1,2\}\) for distinct rows by [C818](Yin_C_A0818_v1.md#statement).
The graph of double edges on rows has at most one common neighbor for adjacent vertices.
Indeed their unit Gram vectors have inner product \(-1/2\), so on a triangle the three sum to zero.
The third vector is determined, and distinct rows have distinct vectors by completeness.
From (4)–(5), if \(p_s=r>0\), then
\[
                      r\lceil y_s/2\rceil\le \deg(s)\le v_r-1.                 \tag{7}
\]
This uses \(y_s\le2(x_{X_i}-1)\) for each \(i\) with \(P_i=s\).

Let \(w_j\) count the directions occurring \(j\) times in \(D\), \(0\le j\le4\).
By (3), deleting any one column part gives the same multiset of multiplicities, namely that of \(p\).
Hence the number of directions of multiplicity \(j\) present in the deleted part is independent of that part.
This follows first at multiplicity four and then successively downwards by counting the entries reduced by one from the preceding level.
Each part therefore contains \(j w_j/4\) such directions.
Thus
\[
          v_r=(1-r/4)w_r+(r+1)w_{r+1}/4,\qquad
              \sum_{s:p_s=r} y_s=(r+1)w_{r+1}\quad(0\le r\le3).                \tag{8}
\]
Write \(F=w_4\), \(h=w_3/4\).
Here \(F>0\), by [C819](Yin_C_A0819_v1.md#the-maximum-after-a-deletion).
Indeed take a \(Y_j\) maximizing \(p\).
Then \(D_j\) has multiplicity one more than the maximum, so it occurs in every part by (3).
Thus \(v_3=F+h\ge4\) by (5), and \(F+3h\le t\).

First suppose \(h>0\).
Then \(h=1\) or \(2\).
If \(v_3\le6\), (7) gives \(y_s\le2\) on this level, so \(4F\le2(F+h)\) and \(F\le h\).
For \(h=1\) this is impossible, and the only larger \(v_3\) possible for \(h=1\) is seven.
There \(F=6,\ t=9\), and the parts are filled by the six common directions and three of the four directions of multiplicity three.
Thus \(v_2=3\) with total \(y\) equal to twelve by (8), impossible by (7).

For \(h=2\), \(v_3\le5\), forcing \(F=2,\ v_3=4,\ t=8\) or \(9\).
If \(t=9\), the remaining one place per part gives \(w_1+2w_2=4\), with \(4\mid w_1\).
If \(w_1=4\), then \(v_1=3\) and its total \(y\) is zero, impossible.
If \(w_1=0\), then \(v_1=1\), contrary to (5).
Thus \(t=8\), with \(v_2=6\), \(v_3=4\), and no other levels since \(w_1=0\) gives zero total \(y\) on level zero.
By (7)–(8), \(y\) is exactly two on level three and four on level two.
At level three each color is on three row pairs, since (5) forces all incident \(X\) classes to have size two.
There are six such classes.
The other four \(X\) classes use only level two by constancy of \(p_{P_i}\) inside each class.
They have size at least three by (4) and thus exactly three since together they contain twelve rows.

Take one size-two class.
Its two rows are joined by a double edge by (4).
For each size-three class each of the two rows must meet that class with total multiplicity four by (4), hence has exactly one double edge to it.
Conversely a row of the size-three class meets the size-two class with total multiplicity two or four, so it has either zero or two double edges to it.
The two rows therefore have a common double neighbor in each of the four size-three classes.
This contradicts the triangle bound.

### The uniform case with four parts

It remains to treat \(h=0\).
Then the maximizers after each deletion are exactly the directions present in all parts.
By (3) the permutations \(V_j\) all take this fixed set to the maximizer set of \(p\).
Since \(V_1=1\) and the columns generate \(H\) as in C819, transitivity gives \(F=v=t\).
Thus every \(p_s=3\).
By (7) and \(t\le9\), all \(y_s\le4\), so \(y_s=4\) for each \(s\).
By (4) every \(x_s\ge3\), hence all equal three.
The three rows in one \(X\) class are pairwise joined by double edges.
In particular \(\deg(s)=6\), so \(7\le t\le9\).

Form two complex \(t\)-square matrices
\[
                  A_{x,s}=\sum_{X_i=x,\ P_i=s}c_i,\qquad
                  B_{s,d}=\sum_{Y_j=s,\ D_j=d}d_j .
\]
Every nonempty entry contains exactly one label by injectivity on the lifted components.
It has modulus one by [C795](Yin_C_A0795_v1.md#when-every-product-occurs-twice).
By (2), the sums in \(AB\) cancel in pairs with fixed \(x,d\).
In the off-diagonal entry \(s,s'\) of \(A^*A\), there is at most one contribution \(\overline{c_i}c_h\) by uniqueness of the row pair.
Its two mates across these rows give exactly the two contributions \(d_j\overline{d_l}=-\overline{c_i}c_h\) to \(BB^*\) there, since \(c_i d_j=-c_h d_l\).
Conversely every such column contribution has a mate pair of these rows by (2).
The diagonal entries are three and four respectively.
It follows that
\[
                  AB=0,\qquad BB^*=10I-2A^*A,\qquad
                                (A^*A)^2=5A^*A .
\]
The last equality follows by multiplying the second by \(A^*A\) on the left.
Thus \(\operatorname{rank}A=3t/5\) by the trace.
This is impossible for \(7\le t\le9\), completing the exclusion of \(k=4\).

Finally drop the distinctness assumption.
When \(t=2,3\), the unit directions within a column part sum to zero by C819, so they are distinct.
This contradicts (1).
When \(t=4\), (1) again excludes distinctness in all parts.
For \(k\ge4\), [the repeated-part argument of C819](Yin_C_A0819_v1.md#three-or-four-labels-per-part) then gives exactly two opposite directions, and the [two-color test of C801](Yin_C_A0801_v1.md#splitting-one-factor-in-half) gives the stated smaller support.

## Current assessment

[Selected decision](#decision-reviewed-transported-direction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:31 |
| status | open |
| reason | The graph at one transported direction, the counts on the colors and the exclusions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The restrictions in (1), the partitions into triples, exclusion of sizes two and three and support reduction for size four. |
| argument | [Argument](#argument) | All steps from (2) through finite lifted components, (5)–(8), the four-by-three subproblem and the final matrix identity. |
| dependency | [C819](Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | The permutation action, sums and deletions within parts, and the repeated direction case for size four. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | The multipartite column counts, the Gram matrix and the bounds on the parameters under row completeness. |
| dependency | [C801](Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | The direction identities and the two-color descent. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | The separate equalities for the two walks and unit moduli after normalization. |
| support | [C817](Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs) | The incoming clique argument adapted here to a transported direction. |

### Decision reviewed-transported-direction

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:35 |
| status | proved |
| reason | The lifted clique argument gives distinct colors and unique row edges, the deletion counts and the trace identity exclude four parts, and the compressed table excludes a single triangle. The independent review verifies all cases and the source scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The restrictions in (1), the partitions into triples, exclusion of sizes two and three and support reduction for size four. |
| argument | [Argument](#argument) | All steps from (2) through finite lifted components, (5)–(8), the four-by-three subproblem and the final matrix identity. |
| dependency | [C819](Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | The permutation action, sums and deletions within parts, and the repeated direction case for size four. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | The multipartite column counts, the Gram matrix and the bounds on the parameters under row completeness. |
| dependency | [C801](Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | The direction identities and the two-color descent. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | The separate equalities for the two walks and unit moduli after normalization. |
| support | [C817](Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs) | The incoming clique argument adapted here to a transported direction. |
| review | [R780](../audits/reviews/Yin_R_A0780_v1.md#finding) | Entire statement and argument, including the triple partitions and size-four support conclusion. |
