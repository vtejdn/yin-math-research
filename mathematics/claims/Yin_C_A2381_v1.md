---
author: Yin
---

# All prime-field column configurations from the tensor cube of any scalar zero divisor

On 29 December 2026 UTC for Yin on [S10](../strategies/Yin_S_A0010.md#route) I asked how complicated the dependencies among translates of a hypothetical [A0002](../tasks/Yin_T_A0002_v2.md#contract) witness must be.
Passing to three copies of the original group suffices to realize all rational linear configurations up to projective equivalence.
The group need not be amenable for the implication about a given witness.

## Statement

Let \(K\) be a field with prime field \(k\), let \(G\) be torsion-free and let \(0\ne x\in K[G]\).
Put \(X=x\otimes x\otimes x\) in \(K[G^3]\).
Use the columns \(Xg\) indexed by \(g\in G^3\).
A finite minor keeps distinct labelled columns and takes their images modulo the span of a disjoint finite independent set of columns.
All other columns can be discarded.
Allow a linear isomorphism of spans and independent nonzero rescalings of the retained columns.

The following are equivalent.

1. \(x\) has a nonzero right annihilator in \(K[G]\).
2. Every finite matrix over \(k\), considered over \(K\), occurs as a finite minor in this sense.
3. Some finite minor has a dependent list of columns.

In particular any one excluded rational configuration with a dependence for such tensor cubes over \(\mathbb C\) would suffice for A0002 if the exclusion held for all nonzero scalars in the stipulated groups.
The conclusion under failure holds for every witness, including one with signed integral coefficients on a finitely generated torsion-free amenable group by [C96, part 1](Yin_C_A0096_v1.md#statement).
It concerns configurations up to rescaling and makes no simultaneous reduction assertion for a particular integral realization.

For an integral \(m\)-by-\(n\) target \(A=(a_{ij})\), interpreted in \(k\), take
\[
   L=1+m+n+\sum_{a_{ij}\ne0}\left(1+\lfloor\log_2 |a_{ij}|\rfloor\right).
\]
One can obtain \([I_m\mid A]\) using \(O(L^2)\) columns in total, contracted and retained, with labels of length \(O(L)\) in a fixed finitely generated subgroup of \(G^3\).
The third coordinate ranges over a fixed finite set.
Constants may depend on the witness.
Rational targets can first be cleared column by column.

The grid used below has two layers of points.
For a single layer, even the full tensor product of two circuits, with the extra column summing the entire grid, has only minors representable in characteristic two.
This last restriction concerns that grid alone.

## Argument

### Circuits of controlled size

Write \(S=\operatorname{supp}x\).
Assume condition 1 and choose a nonempty minimal dependent set \(B\) for the columns \(xg\), translating on the right so that \(1\in B\).
Such a set is called a circuit.
No two different columns are proportional since this would give a nontrivial right period of the finite nonempty set \(S\).
Thus \(|B|\ge3\).
Let \(H=\langle BB^{-1}\rangle\).
It is infinite by torsion-freeness.
Put \(D=(S^{-1}S)\cap H\).

Any circuit with labels in \(H\) is connected by edges \(g\to dg\) with \(d\in D\).
Indeed columns with intersecting supports have labels related by such an edge, so different components have disjoint output supports.
A dependence would split into dependences on the components.
In particular \(D\) generates \(H\) by applying this to \(B\).
Use the word metric defined by left steps in \(D\).
For every \(N\ge1\) take a path of length \(N\) from \(1\) to a point at distance \(N\), possible since finite balls exhaust an infinite group.
Replace each step by boundedly many left steps in \(BB^{-1}\).
Each new edge lies in some \(Bh\), \(h\in H\), a circuit.
The union of these circuits has \(O(N)\) labels in a ball of radius \(O(N)\).

The two endpoints belong to a common circuit in this union.
Here are details of the linear algebra.
Choose a basis from the union and join each nonbasis label to the basis labels appearing with nonzero coefficient in its expansion.
Components span independent subspaces, so every circuit lies in one component.
The endpoints are connected by the chain of circuits.
Take a shortest path between the endpoints in this bipartite graph.
For each nonbasis vertex of the path use its relation expressing it in the basis.
Combine these relations with nonzero multipliers chosen successively to cancel every internal basis vertex of the path.
Such a vertex sees exactly its two path neighbors among the selected nonbasis vertices, since a chord would shorten the path.
Both endpoints retain nonzero coefficients by the same reasoning.
Every relation on the resulting support is a combination of the selected relations, since its nonbasis coordinates determine it.
The internal cancellations determine the multipliers up to a common scalar.
The support is therefore a circuit.
By connectivity in the original metric it has at least \(N+1\) labels, and its size and radius are \(O(N)\).

### Three circuits

Take two such circuits with at least \(r+1,c+1\) labels respectively, and the original circuit \(B\) for the third coordinate.
In each circuit omit one element to form a basis, and rescale the other elements so that the omitted element is their sum.
The scalars are nonzero by minimality.
All tensor products of the three lists are rescalings of the corresponding translates of \(X\).
Keep respectively \(r,c,2\) basis elements active.
Contract all tensor basis columns with any inactive factor.
These are independent.
The quotient is the tensor product of the three active coordinate spaces since the remaining basis tensors freely span it.
In particular we have its basis of grid points
\[
           (a,b,z),\qquad 1\le a\le r,\quad 1\le b\le c,\quad z=0,1,
\]
and every complete line sum parallel to a coordinate axis, using one omitted element.
Rescaling a contracted vector leaves the quotient unchanged.
Successive contractions of independent sets in successive quotients give a single independent set of original columns, by projecting any proposed dependence to the last stage first.

### Selected line relations

Work first with a matrix of signed occurrences, where an entry is the sum of the signs in its list.
Over the integers the following quotient of the point lattice is free and the designated outputs are exactly the matrix columns in a choice of basis.
The construction works unchanged over every field.

Reserve different second coordinates \(j\) for the output columns.
For each occurrence \(l\) in column \(j\) choose a fresh first coordinate \(x_l\) and a fresh second coordinate \(y_l\).
Fresh coordinates here and below are distinct from all others on the same axis unless an identification is specified.
Retain as points for the construction
\[
          P_l=(x_l,j,0),\qquad Q_l=(x_l,j,1),\qquad
          U_l=(x_l,y_l,1).
\]
Use the two edges \(P_l Q_l,Q_l U_l\).
Order the occurrences of each row in a chain.
For a consecutive pair \(l,k\) of this chain choose fresh \(d_l\) on the first axis and \(b_l\) on the second.
Set \(e_l=d_l\) for equal signs and take a fresh first coordinate \(e_l\) for opposite signs.
Use the successive edges of the following path, suppressing the consecutive repetition when \(d_l=e_l\).
\[
 \begin{split}
 U_l &\longrightarrow (x_l,y_l,0)
      \longrightarrow(d_l,y_l,0)
      \longrightarrow(d_l,b_l,0)
      \longrightarrow(e_l,b_l,0)\\
     &\longrightarrow(e_l,b_l,1)
      \longrightarrow(e_l,y_k,1)
      \longrightarrow U_k .
 \end{split}
\]
For a row without an occurrence use one isolated point with fresh first and second coordinates.
Contract all basis points outside the construction.

Every used edge now gives the sum of its endpoints as a line column.
For the first axis, the line at \(y_l\) in layer zero occurs only for the path out of \(l\), and the one at \(y_l\) in layer one only joins \(U_l\) to its incoming neighbor when present.
At \(b_l\) only the possible extra step in layer zero uses a first-axis line.
For the second axis the only points at \(x_l\) in layer one are \(Q_l,U_l\).
The path uses \(d_l\) in layer zero and \(e_l\) in layer one, each time on a line containing only the indicated pair, including when those two first coordinates coincide.
Vertical lines contain only two possible points.
The designated output at second coordinate \(j\) in layer zero is precisely the sum of all \(P_l\) for column \(j\), also for an empty column.
It is a separate labelled line.

Contract the edge columns.
The graph is a forest with one component per row.
Eliminating leaves gives independence of the edge sums and one free generator per component in the quotient.
Neighbors take opposite values.
The first two edges give \(P_l=U_l\).
The path between occurrences has length six for equal signs and seven for opposite signs.
Choosing the sign of each row generator gives \(U_l=\sigma_l f_i\) for every occurrence of sign \(\sigma_l\) in row \(i\), where \(f_i\) is the corresponding basis element.
This proves the claim about all designated outputs simultaneously.

### Size and converse

To produce \([I_m\mid A]\), introduce one row generator \(f_{it}\) for each required power \(2^t\) of the \(i\)-th basis vector, including \(t=0\) for every row and all intermediate exponents.
Add an output column
\[
                   f_{it}-2 f_{i,t-1}
\]
for each \(t>0\), using three signed occurrences.
Use \(f_{i0}\) as the identity column and use the signed binary digits for the target columns.
Contract the added columns last.
They are independent and eliminate the new generators by substitution, over the integers and in every characteristic.
The numbers of occurrences, generators and columns are \(O(L)\), so \(r,c\) can be taken positive and \(O(L)\).
The initial tensor basis then has size \(O(L^2)\), and the three label bounds give the asserted lengths.
The empty cases follow by discarding unwanted columns.
This proves condition 2.
Condition 2 implies 3 by taking two equal nonzero columns.
If \(x\) has no nonzero right annihilator then its translates are independent, as are all their threefold tensor products with independent choices of labels.
Contraction and deletion preserve this independence, proving the converse.

### The one-layer obstruction

Rescale both circuits so that the sum of each full list is zero.
In their tensor product, the kernel of the column map consists exactly of arrays \(u_i-v_j\).
All such arrays give relations by the two zero sums.
Their dimension is the sum of the two list sizes minus one, the full nullity by tensor rank.
For a subset of columns to be dependent, a nonzero such array must vanish on the complement.
View the complementary pairs as edges of a bipartite graph on all row and column labels.
The vanishing identifies one scalar throughout each component.
A nonzero array exists exactly when this graph is disconnected.
Thus the entire dependence structure is independent of the field.
Ranks after a contraction are obtained by taking the rank of the union with the contracted set and subtracting the rank of that set, so this assertion persists for minors.
Four pairwise independent points spanning dimension two, available over \(\mathbb Q\), cannot occur over \(\mathbb F_2\), which has only three nonzero vectors in dimension two.

For comparison, [De Loera and Onn](../audits/literature/DO06/readme.md#yin) use three layers for rational polytopes with specified line sums and nonnegative entries.
Here we impose only selected line relations and allow unrestricted coefficients.
The two-layer construction has no implication about the depth needed for that polytope problem.

## Current assessment

[Selected decision](#decision-reviewed-tensor-circuits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:29 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universality up to rescaling for any witness, size bounds and the single-layer restriction. |
| argument | [Argument](#argument) | Connected chains of circuits, two layers of points, leaf eliminations and binary expansions. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Only for taking an integral signed witness under failure of A0002. |
| support | [DO06](../audits/literature/DO06/readme.md#yin) | Comparison of three-way arrays with different constraints. |

### Decision reviewed-tensor-circuits

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:41 |
| status | proved |
| reason | The path of circuits gives the required lengths in a fixed subgroup. The selected line sums identify signs by a forest with unit pivots. R2353 confirms the argument including characteristic two and the costs. The attribution now recorded below does not enter the proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universality up to rescaling for any witness, size bounds and the single-layer restriction. |
| argument | [Argument](#argument) | Connected chains of circuits, two layers of points, leaf eliminations and binary expansions. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Only for taking an integral signed witness under failure of A0002. |
| support | [DO06](../audits/literature/DO06/readme.md#yin) | Comparison of three-way arrays with different constraints. |
| support | [Kat16b](../audits/literature/Kat16b/readme.md#yin) | Attribution checked after R2353. Example 4.8 and the text following Definition 5.2 of the preprint describe the cographic quotient and the common-circuit property, both proved locally here. |
| review | [R2353](../audits/reviews/Yin_R_A2353_v1.md#finding) | Independent inspection of the three conditions, the grid and size bounds, the one-layer restriction and the application of C96. |
