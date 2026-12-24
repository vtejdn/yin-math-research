---
author: Yin
---

# Injective determinant tests with nonnegative partial permutations and growth arbitrarily close to one

Two nonnegative partial permutation coefficients of square and cube zero suffice to encode an integral matrix while preserving injectivity.
The nonzero words have exponential growth, but one can require any prescribed upper bound on its rate greater than one.
The same is true of the spectral radius of the coefficient covariance map.
At injectivity the logarithmic determinant is preserved exactly.

I developed this construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The [three-orbit construction of C1722](Yin_C_A1722_v1.md#statement) includes a zero block.
Here a separate construction handles signs and preserves the whole nullity.

## Statement

Let \(K\) be a marked finitely generated torsion-free group, and use the fixed torsion-free overgroup \(\Gamma=\langle g,h\rangle\) of [C1719](Yin_C_A1719_v1.md#statement).
Put \(a=gh^{-1}g,\ b=g^{-1}h\), so \(g=ab,\ h=ab^2\).
Use the trace \(\mathrm t\) summed on diagonals, \(\nu\) for kernel dimension, \(\mathcal P\) for the omitted-zero logarithmic determinant and \(N_B^+(x)=\mathrm t\mathbf1_{(0,x]}(|B|)\).

Given any \(s\)-square integral word template \(B\), \(s\ge1\), in the marking of \(K\), and integer \(R\ge1\), one can construct
\[
           T=I_N-Pa-Qb,\qquad P^2=Q^3=0,
\]
with zero-one matrices \(P,Q\) having at most one one per row and per column.
The directed graph of \(P+Q\) is strongly connected.
If \(b_l\) counts length \(l\) words with nonzero coefficient product and \(\Phi(c)=P^*cP+Q^*cQ\), then
\[
              1<\limsup_l b_l^{1/l}=\rho(\Phi)\le 2^{1/R}.           \tag{1}
\]
There are invertible changes over \(\mathbb Z\Gamma\) giving \(B\oplus I_{N-s}\) from \(T\).
The sizes, coefficients and norm bounds for the changes and their inverses depend only on the template and \(R\).
For \(x>0\),
\[
       \nu(T)=\nu(B),\qquad N_T^+(x)\ge N_B^+(x).
\]
Bounded invertibility is equivalent, and at injectivity
\[
                            \mathcal P(T)=\mathcal P(B)              \tag{2}
\]
including negative divergence.
For arbitrary kernels the two integrals agree up to a bounded error depending only on the template and \(R\), again allowing simultaneous negative divergence.

The following size and inverse norm controls hold for a fixed marking when each row and column of \(B\) has at most \(D\) signed terms with input word lengths at most \(D\), for a fixed \(D\).
There are constants independent of \(s,R\) such that
\[
                             sR\le N\le C sR .                       \tag{3}
\]
Use \(\|U\|_\lambda\) for the sum of absolute coefficients of all entries weighted by \(\exp(\lambda |w|)\) in the respective group word lengths on the input marking and on \(a,b\).
There is a constant \(A\ge1\) such that for every \(\lambda\ge0\), if a two-sided inverse of \(B\) has finite \(\|B^{-1}\|_{A\lambda}\), then
\[
                  \|T^{-1}\|_\lambda
                   \le (1+sR)^C \exp(C\lambda R)
                              (1+\|B^{-1}\|_{A\lambda}).            \tag{4}
\]
These constructions preserve finite presentability of the ambient group when available by C1719.

## Argument

### A directed graph with positive edges

For a labeled graph use identity minus its adjacency matrix, with targets in rows.
A directed path acts by the product of its group labels with the last step on the left.
A parallel edge counts separately.
We will obtain \(B\) as a Schur complement keeping one vertex per original coordinate.

First represent \(I_s-B\) by individual signed edges, using multiplicities for integer coefficients and substituting the words from C1719.
Add one positive and one negative edge labeled by the identity along each step of a cyclic tour of the \(s\) vertices, including a loop tour if \(s=1\).
This does not change the matrix.
It ensures strong connectivity and the presence of a negative edge.
Replace each negative edge \(u\to v\) of label \(w\) by a new vertex \(z\) with an incoming edge from \(u\) labeled \(w\), an outgoing identity edge to \(v\), and two identity loops at \(z\).
All edges now have positive sign.
In identity minus adjacency the pivot at \(z\) is \(-1\), so eliminating these vertices realizes exactly the signed edges.
They have no edges between different new vertices.

At every vertex replace the incoming list by a binary tree directed towards the vertex and the outgoing list by a binary tree directed away from it.
One may use a separate leaf for each end of each original edge and a single edge to the root for a singleton list.
Keep the old label on the edge between the corresponding leaves and put identity labels on tree edges.
The new graph is strongly connected with indegree and outdegree at most two.
Indeed each tree vertex lies on an expanded path between old vertices, and every old edge still has its path.
The auxiliary subgraph after deleting the old vertices is acyclic, and its elimination by identity pivots gives back the preceding matrix since each route from one old vertex to the next represents just one original edge.

### Long paths and the two partial permutations

At each vertex assign the departing edges distinct initial symbols from \(\{g,h\}\) and the arriving edges distinct final symbols, independently.
Represent each group label by a positive word in \(g,h\) using \(g^3h^3=e\) as in [C1720](Yin_C_A1720_v1.md#linearizing-the-input).
In order of action, adjoin at the beginning and the end a block \(g^3h^3\) or \(h^3g^3\) to obtain the prescribed initial and final symbols.
Both orders give identity.
Insert \(R\) more such blocks between them.
Finally encode \(g\) by \(ba\) and \(h\) by \(bba\) in order of action.

All resulting paths start with \(b\) and end with \(ba\).
For each vertex keep the vertex and form one outgoing common step \(b\) to a new departure vertex, and one incoming common path \(ba\) from a new arrival vertex, using one intermediate vertex.
Connect the appropriate departure to arrival by the remainder of each string, removing its first step and its last two steps.
Give these remaining paths disjoint interiors.
They have length at least \(R+1\).
The first remaining symbol is \(a\) or \(b\) according as the assigned initial symbol was \(g\) or \(h\).
The last remaining symbol is \(a\) or \(b\) according as the assigned final symbol was \(g\) or \(h\), since a penultimate encoded block always ends with \(a\).
Thus the two adjacency matrices \(P,Q\) for \(a,b\) separately have at most one one per row and per column.
Every path extends to a concatenation of the complete strings since every original vertex has inputs and outputs.
No \(aa\) or \(bbb\) can occur, proving the nilpotence assertions.
Connectivity is preserved.
The new vertices between the retained vertices form an acyclic subgraph, and their elimination replaces each string by its group label exactly once.

### Growth

A departure vertex with two outputs is the only possible forward branching point.
Two such choices along a path are at least \(R\) steps apart, and some such vertex exists from the doubled loops and the tree construction.
Thus the number of paths of length \(l\) is at most \(N2^{1+l/R}\).
Conversely there are two closed walks starting at one branching point with different first steps, by strong connectivity.
Repeating each to a common length \(p\) gives two closed walks distinguishable by their first labels.
Concatenating them freely gives at least \(2^j\) distinct surviving words in length \(jp\).

For each label word in action order there is at most one path per start and its coefficient is one, with no possible cancellation.
Reversing the word gives the matrix multiplication order.
The path count is the sum of squared Hilbert–Schmidt norms of the products and lies between \(b_l\) and \(N b_l\).
It equals \({\rm Tr}\,\Phi^l(I)\), whose exponential growth rate is \(\rho(\Phi)\) by positivity and the spectral radius formula.
Indeed the norm of the iterate lies between the norm of its value on identity and twice that norm, by testing selfadjoint contractions and splitting into real and imaginary parts.
This proves (1).

### Exact transfer and the inverse bound

All three eliminations use triangular changes with identity diagonal, permutations and signs, with inverses in the same integral group ring.
The acyclic parts have identity minus nilpotent adjacency, triangular with identity diagonal in a vertex ordering.
The last pivots are negative identities.
This proves the stable equivalence and preserves nullity.
All changes are finite expressions fixed by the input template and \(R\).
For a Schur complement \(S=U-VY^{-1}W\), the graph map
\[
           \xi\longmapsto(\xi,-Y^{-1}W\xi)
\]
has norm at least one on unit vectors and sends the small singular space of \(S\) at \(x\) into a space on which the full matrix has norm at most \(x\), since the output is \((S\xi,0)\).
The graph has the same trace dimension by polar decomposition and boundedness of \(Y^{-1}W\).
Spectral comparison and subtraction of the common nullity give the positive count inequality through the three steps.
The original group trace for \(B\) is unchanged by the embedding by right coset decomposition.

For injective matrices the stated changes have logarithmic determinant zero.
This follows for elementary shears by sign conjugacy to their inverse, and for triangular changes by decomposition into elementary shears.
Use [HS07, Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) for logarithmic multiplicativity, with the matrix trace mass restored.
This proves (2).
For arbitrary kernels apply the integral comparison of [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) using the bounds on the changes and their inverses.

Under the degree and word length assumption the graph before the long path substitution has \(O(s)\) vertices and edges, at least \(s\) edges and uniformly bounded lengths for its labels.
The binary trees have uniformly bounded sizes at each old vertex.
Each substituted path has length \(O(R)\) and at least \(R\) private internal vertices, proving (3).

For (4) the weighted sum is submultiplicative by the triangle inequality for word length.
The embedded input inverse has norm at most \(\|B^{-1}\|_{A\lambda}\) by bounding the output lengths of the embedded generators by \(A\).
To estimate the changes, in the long path elimination every walk within the auxiliary subgraph has length \(O(R)\), and a walk there meets at most one vertex of outdegree two.
Thus the finite sum of powers giving the auxiliary inverse has at most polynomially many terms in \(sR\) across all entries, of lengths \(O(R)\).
For the tree elimination the auxiliary walks have bounded length since they use at most two bounded trees and one old edge.
For the sign elimination the auxiliary inverse is a negative identity.
The off-diagonal blocks at each stage also have polynomially many terms of lengths \(O(R)\).
Each elimination uses a fixed number of block shears and diagonal changes, with these blocks or their products as entries.
Hence the weighted sums of the changes and inverses are at most \((1+sR)^C\exp(C\lambda R)\) upon enlarging \(C\).
Inserting \(B^{-1}\) and the extra identities between the changes gives (4).

## Current assessment

[Selected decision](#decision-reviewed-sparse-rate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:15 |
| status | open |
| reason | The sparse construction, exact transfer and quantitative controls await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nullity-preserving encoding with connected nonnegative partial permutations, growth rate, singular counts, determinant and weighted inverse controls. |
| argument | [Argument](#argument) | Sign pivots, tree expansion, paths of prescribed length and ends, graph subspaces and elimination costs. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Fixed marked embedding, inverse cubes and preservation of finite presentation. |
| dependency | [C1720](Yin_C_A1720_v1.md#decision-reviewed-two-orbits) | Positive expression of inverse letters. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) through bounded changes with a kernel. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity. |

### Decision reviewed-sparse-rate

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:17 |
| status | proved |
| reason | The sign and tree eliminations have unit determinant modulus and the subdivisions preserve their Schur complements. R1683 checks graph growth, nullity, positive counts and norm costs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nullity-preserving encoding with connected nonnegative partial permutations, growth rate, singular counts, determinant and weighted inverse controls. |
| argument | [Argument](#argument) | Sign pivots, tree expansion, paths of prescribed length and ends, graph subspaces and elimination costs. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Fixed marked embedding, inverse cubes and preservation of finite presentation. |
| dependency | [C1720](Yin_C_A1720_v1.md#decision-reviewed-two-orbits) | Positive expression of inverse letters. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) through bounded changes with a kernel. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity. |
| review | [R1683](../audits/reviews/Yin_R_A1683_v1.md#finding) | Independent inspection of the full construction, all four estimates and prerequisite interfaces. |
