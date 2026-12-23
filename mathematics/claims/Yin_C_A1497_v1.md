---
author: Yin
---
# Trinomials detected by a real character on a dihedral cover

The two reflections give a cycle of cosets, and optimal permutations on that cycle use only fixed points and neighboring transpositions.
The remaining ties occur on paths of odd length.
A trivial return on one of these paths would force the normalized generators into a cyclic group.

I obtained the result on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [the finite cover comparison](Yin_C_A1496_v1.md#statement) for a nonabelian deck group.

## Statement

Let \(G=\langle x,y\rangle\) be torsion-free with \(1,x,y\) distinct.
Suppose \(G\) maps onto a finite dihedral group of order \(2m\), \(m\ge2\), with kernel \(K\) admitting a nonzero homomorphism to \(\mathbb R\).
For all nonzero complex \(a,b,c\),
\[
                  \ell_G(a+b x+c y)\ge\log\min(|a|,|b|,|c|).           \tag{1}
\]
Here \(\ell_G(T)=\tau_G\log|T|\) for left convolution with regular trace, counting any nonzero kernel as \(-\infty\).
In particular \(T\) is injective with nonnegative logarithm for nonzero Gaussian integer coefficients.
Right translation of the labels and restriction to their normalized subgroup give the same conclusion for three distinct labels in an ambient group.

## Argument

### Square classes of reflections

We can arrange that \(x,y\) map to reflections.
If only one does, right translate by its inverse, making the two labels of rotation type into reflections, and relabel.
The subgroup generated is unchanged because one of the original labels was the identity.
Right translation preserves singular values in law, and the subgroup restriction preserves the regular trace.
The product of the two reflections generates the rotations since the images generate the dihedral group.
For \(m=2\) the quotient is abelian of order four, so [C1495](Yin_C_A1495_v1.md#statement) gives (1).
Assume \(m\ge3\).

On \(V=K_{\rm ab}\otimes_{\mathbb Z}\mathbb Q\) write \(C_g[k]=[g^{-1}k g]\).
This is a right action, so \(C_{g h}=C_h C_g\).
It factors through the quotient, and \(V\ne0\) is finite dimensional by the hypothesis and finite generation at finite index.
Write
\[
           X=C_x,\qquad Y=C_y,\qquad R=XY,\qquad U=[x^2],\quad W=[y^2].
\]
Thus \(X^2=Y^2=I,\ R^m=I,\ XU=U,\ YW=W\).

If \(R\) fixes a nonzero vector, the averaging projection onto the fixed space gives a nonzero invariant real functional on \(V\).
The resulting character on \(K\) extends to the preimage of the rotations by the averaging formula [C1492 (4)](Yin_C_A1492_v1.md#passing-to-a-cyclic-character) with trivial multiplier.
This preimage has index two, so again [C1495](Yin_C_A1495_v1.md#statement) gives (1).
We may assume
\[
                          V^R=0 .
\]
Then \([(xy)^m]=[(yx)^m]=0\) since each is fixed by the rotations.
At least one of \(U,W\) is nonzero.
Indeed \(K\) is normally generated in \(G\) by \(x^2,y^2,(xy)^m\), since killing them leaves at most \(2m\) alternating forms by the usual dihedral relations and the quotient already has that size.
Their conjugate classes span \(V\).

Choose a \(\mathbb Q\)-linear injection \(f:V\to\mathbb R\) by assigning rationally independent reals to a basis.
We apply [C1496](Yin_C_A1496_v1.md#statement) to the scalar \(T\) over \(K\), scoring with \(\chi(k)=f([k])\).

### The cycle of cosets

Identify the row and column copies of the quotient for describing permutations.
The two reflections act by the two alternating families of edges on a single undirected cycle of length \(2m\).
Indeed the graph is connected, both reflections are fixed point free and their neighbors are distinct.
The identity gives a loop at each vertex.
Each permutation is a collection of disjoint neighboring transpositions with loops at the unused vertices, or is one of the two complete directed tours.
A tour has score zero, since representatives telescope and the return product is conjugate to \((xy)^m\) or \((yx)^m\).
A loop also has score zero.
An undirected edge for \(x\) based at \(gK\) gives a transposition of score \(f(C_g U)\), by summing the scores in both directions.
For \(y\) the corresponding vector is \(C_g W\).

Starting at \(gK\) and moving first along \(x\), these score vectors in successive pairs are
\[
                        C_g R^j U,\quad C_g R^j X W
                    \qquad (0\le j<m).
\]
The two sums separately vanish since \(I+R+\cdots+R^{m-1}=0\).
At least one family has both positive and negative scores by injectivity of \(f\).
Taking a positive transposition and otherwise loops excludes both tours from optimality.
No negative transposition can occur in an optimum, since two loops can replace it.
If one vector family is zero, all positive edges of the other family must be used since they are disjoint and alone realize the sum of all positive scores.
The zero edges between unused vertices are disjoint, and the optional transpositions on these edges have return \(x^2\) or \(y^2\) up to conjugation and inversion against the two loops.
This return is nonidentity by torsion-freeness.
The optimal union thus consists of isolated matched edges and cycles of length four in the bipartite graph, so [C1496 (2)](Yin_C_A1496_v1.md#statement) gives (1).

### A prohibition on even paths

Assume both vector families are nonzero.
Every transposition occurring in the optimal union has strictly positive score.
There is no path of an even positive number of such edges for which the sums of scores in alternating positions agree.
Indeed, for \(2l\) edges starting with \(x\), equality and injectivity of \(f\) give
\[
            Z=(I+R+\cdots+R^{l-1})U
             =(I+R+\cdots+R^{l-1})R W ,
\]
using \(XW=R W\).
Since \(X R X=R^{-1}\), applying \(X\) to the first sum gives \(R^{1-l}Z\).
Applying it to the second gives \(R^{-l}Z\), using \(XW=R W\) again.
This forces \(RZ=Z\), hence \(Z=0\), contradicting the strictly positive sum \(f(C_g Z)\).
For a path starting with \(y\) interchange the generators, which replaces \(R\) by its inverse.

### The only ties have nontrivial return

By the [row potentials in C1493](Yin_C_A1493_v1.md#retaining-the-union-of-the-optimal-matchings) there are numbers \(p_i,b_j\) such that each score from \(j\) to \(i\) is at most \(p_i+b_j\), with equality exactly on the optimal union.
Write \(h_i=p_i+b_i\).
A loop has score zero, so \(h_i\ge0\), with equality exactly where a loop is allowed in the union.
For each allowed transposition along an edge \(\{i,j\}\), its score equals \(h_i+h_j\).

The allowed undirected edges form disjoint paths since some edge has negative score.
In a path, two vertices at even positive distance cannot both admit loops since the alternating sum between them would telescope to zero.
Thus there are at most two such vertices, of opposite parity.
An isolated vertex is forced to use its loop.
A single allowed edge either is forced or permits loops at both ends.
For a path of at least two edges each endpoint must permit a loop.
Otherwise the endpoint edge would be forced, excluding the next edge.
Thus on every path with a choice only the two endpoints permit loops, and its length is odd.

On such a path the two choices are the alternating transpositions starting from its first edge, or the two endpoint loops together with the complementary alternating transpositions.
They differ on a single bipartite cycle since following the first choice forward and the second backward visits the even sites in increasing order and then the odd sites in decreasing order, numbering the path from zero.
For length \(2l+1\) starting with \(x\) the return group element up to conjugation is
\[
                                \bigl(x(y^{-1}x)^l\bigr)^2 .
\]
Indeed each outward and inward traversal has the alternating labels \(x,y^{-1},\ldots,y^{-1},x\), with an identity at each turn.
If the return were trivial, torsion-freeness would give \(x=(y^{-1}x)^{-l}\), making both \(x\) and \(y\) powers of \(y^{-1}x\).
This contradicts the noncyclic quotient.
The other starting label gives the same conclusion by interchange.
Forced assignments give single bipartite edges.
Every remaining vertex has degree two and belongs to one of the cycles just checked.
Finally, [C1496 (1)–(2)](Yin_C_A1496_v1.md#statement) bounds \(2m\ell_G(T)\) below by the sum of the coefficient logarithms on an optimal matching, proving (1).

## Current assessment

[Selected decision](#decision-reviewed-dihedral-covers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:51 |
| status | open |
| reason | The dihedral argument and all matching and logarithmic interfaces await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform lower bound by the minimum coefficient for a trinomial detected by a real character of a finite dihedral kernel. |
| argument | [Argument](#argument) | Evaluate transposition scores on square classes, exclude even ties using the rotation action, and rule out trivial returns on odd paths by torsion-freeness. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-initial) | Optimal union comparison for a finite-index kernel and cycle contributions. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | First bound for abelian quotients of orders two and four. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Averaging extension for an invariant character on the rotation preimage. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Row and column potentials tight exactly on the optimal union. |

### Decision reviewed-dihedral-covers

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:55 |
| status | proved |
| reason | I accept the proof. A balanced even path would give a fixed rotation vector with strictly positive sum, and a trivial return on an odd path would force the normalized generators into a cyclic group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform lower bound by the minimum coefficient for a trinomial detected by a real character of a finite dihedral kernel. |
| argument | [Argument](#argument) | Evaluate transposition scores on square classes, exclude even ties using the rotation action, and rule out trivial returns on odd paths by torsion-freeness. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Optimal union comparison for a finite-index kernel and cycle contributions. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | First bound for abelian quotients of orders two and four. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Averaging extension for an invariant character on the rotation preimage. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Row and column potentials tight exactly on the optimal union. |
| review | [R1456](../audits/reviews/Yin_R_A1456_v1.md#finding) | Independent inspection of the full statement and argument, rotation fixed vectors, alternating paths, returns and all cited interfaces. |
