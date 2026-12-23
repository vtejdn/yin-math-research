---
author: Yin
---
# Three labels with infinite image in the isometry group of the plane

For these labels the finite cover calculations give a combinatorial choice of leading terms.
Except at one possible relation the support alone forces a unique product against every nonempty finite set.
Even at the relation, three nonzero homogeneous terms in a crossed product over a division ring cannot have a zero divisor on either side.

I obtained the result on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [rank question](../tasks/Yin_T_A0004_v2.md#contract) using [S49](../strategies/Yin_S_A0049.md#route).
It packages the matching conclusions of [C1495](Yin_C_A1495_v1.md#statement) and [C1497](Yin_C_A1497_v1.md#statement) for subsequent use with coefficients over a subgroup.

## Statement

Let \(Q=\langle x,y\rangle\) be torsion-free with \(1,x,y\) distinct.
The following conditions are equivalent.

1. \(Q\) admits a homomorphism with infinite image into the Euclidean isometry group of the plane.
2. There is a finite abelian or finite dihedral quotient of \(Q\) whose kernel admits a nonzero homomorphism to \(\mathbb R\).

Assume these conditions.
After possibly right translating all labels by the inverse of one of them and relabeling as \(1,x,y\), there is a normal \(H\) of finite index \(d\) with the following selection.
Use representatives \(z_s\) of \(s\in Q/H\).
For a label \(t\), the edge from column \(s\) to row \(ts\) has entry \(z_{ts}^{-1}t z_s\in H\).
Give row sites \(z_s h\) and column sites \(z_s h\) levels
\[
             \chi(h)+p_s,\qquad \chi(h)+b_s ,
\]
respectively, for an additive \(\chi:H\to\mathbb R\) and real constants \(p_s,b_s\).
Choose these data so each row site \(t g\) is at most as high as column site \(g\).
Retain exactly those edges giving equality, which is independent of \(h\).
One gets either of the following outcomes.

* The retained bipartite graph is a union of isolated matched edges and disjoint cycles covering all sites downstairs, with every cycle having nonidentity return in \(Q\).
  The return multiplies labels and inverse labels on the left around the cycle as in [C1496](Yin_C_A1496_v1.md#statement).
* The cover is cyclic of order six, with residues \(0,1,2\), the actual relation \(xyx=y^2\) holds, and the retained edges are the union of
  \[
                 (1,x,x,y,1,y),\qquad (x,x,x,x,y,1)                    \tag{1}
  \]
  in column order \(0,\ldots,5\).

In the first outcome every nonempty finite \(F\subset Q\) has at least one uniquely represented product in \(\{1,x,y\}F\).
This property transfers back through a right translation of the labels by applying it with the inversely translated \(F\).
In either outcome, in **any crossed product of a division ring by \(Q\)**, the sum of three nonzero homogeneous terms of the indicated degrees has no nonzero left or right annihilator.
The latter assertion holds also over an ambient group containing \(Q\) and in arbitrary characteristic.
A crossed product here has one invertible basis element per group element, with homogeneous multiplication twisted by automorphisms and nonzero factors of the division ring.

## Argument

### Infinite planar images

First suppose the planar image is infinite.
If its linear part is infinite, the subgroup acting by orientation preserving isometries has index at most two and maps onto an infinite finitely generated subgroup of the circle of rotations.
It therefore admits a nonzero real character.
If the linear part is finite, the kernel of the linear part maps onto an infinite subgroup of translations, giving the required character by projection to a coordinate.
A finite subgroup of the orthogonal group of the plane has cyclic rotation subgroup, and any reflection inverts the rotations and has square one, giving exactly the required types.

Conversely, let \(N\) be the kernel in condition 2.
On the nonzero finite-dimensional real space \(V=N_{\rm ab}\otimes\mathbb R\), conjugation \(v\mapsto v\cdot g\) by \(n\mapsto g^{-1}n g\) gives a right action of the finite quotient.
Use an invariant inner product by averaging.
There is an invariant subspace of dimension one or two.
For an abelian quotient take a common complex eigenvector and use its real and imaginary parts.
For a dihedral quotient choose an eigenspace of the rotation generator on the complexification.
If its eigenvalue is real, diagonalize a reflection on this real eigenspace.
Otherwise a reflection followed by complex conjugation is an antilinear involution on the eigenspace.
It has a nonzero fixed vector, by taking a vector plus its image or first multiplying by \(i\).
The real and imaginary parts of this fixed vector span the required real plane.
Project \(V\) orthogonally to the chosen space \(E\) and denote by \(\psi:N\to E\) the resulting nonzero homomorphism.

Write \(L=Q/N\) and choose representatives \(s_v\) for \(v\in L\).
With bars denoting images in \(L\), put
\[
            D(g)=|L|^{-1}\sum_{v\in L}
                  \psi(s_{\bar g v}^{-1}g s_v)\cdot s_v^{-1}.
\]
Inserting \(s_{\bar h v}\) between \(g\) and \(h\) and using \(v^{-1}=(\bar h v)^{-1}\bar h\) in the first sum gives \(D(gh)=D(g)\cdot h+D(h)\).
Equivariance of \(\psi\) gives \(D|_N=\psi\).
Thus \(z\mapsto z\cdot g+D(g)\) defines a right isometric action, with infinite translation image on \(N\).
Pass to inverses to get a homomorphism, and extend by the identity on the perpendicular line if needed.

### Selection in finite covers

For an abelian quotient take the cyclic character provided by [C1492](Yin_C_A1492_v1.md#passing-to-a-cyclic-character) and use its kernel as \(H\).
When its order is one, \(Q\) has a nonzero real character.
Orient its sign so the maximum on the three labels occurs once, possible since they generate.
Use the character as row level and add the maximum to obtain the column level.

At order \(d>1\), if two residues coincide put the remaining label at the identity by right translation.
The common residue generates, so normalize it to one.
The [score realization of C1492](Yin_C_A1492_v1.md#realizing-prescribed-scores) allows arbitrary complex \(v_i\) even here.
Indeed the cocycle values cannot be a linear combination of the constants and the character values, by the same argument using generation and the nonzero restriction.
Score the identity by zero and the other two labels by opposite values of \(\cos(2\pi j/d+\theta)\) in column \(j\), with no zero samples.
The individual winners all shift by one, hence give a unique permutation.

For three different residues, [C1492](Yin_C_A1492_v1.md#the-three-intervals), [C1493](Yin_C_A1493_v1.md#statement) and [C1494](Yin_C_A1494_v1.md#statement) give a unique optimal matching except possibly for the order-six marking of (1).
The row potentials in C1493 retain exactly the optimal union.
The resulting levels are of the required form since right translation by \(h\in H\) adds the same real character to all of them.
In the remaining marking [C1495](Yin_C_A1495_v1.md#the-two-permutations) retains (1).
It consists of two single edges and one cycle returning \(yx y^{-2}x\), trivial exactly when \(xyx=y^2\).

For a dihedral quotient the abelian cases in [C1497](Yin_C_A1497_v1.md#square-classes-of-reflections) provide a kernel with a real character at index two or four, covered above.
In the remaining case use the dihedral kernel and the character selected there.
The [path argument](Yin_C_A1497_v1.md#the-only-ties-have-nontrivial-return) gives precisely single edges and cycles with nonidentity returns.
The [levels of C1496](Yin_C_A1496_v1.md#inducing-the-matrix-and-selecting-edges) realize that selection.

### Finite supports and coefficients

In the first outcome the graph on actual group elements obtained by retaining equality has only isolated edges and doubly infinite paths.
Indeed a circuit in a lift of a cycle would give a positive power of its nonidentity return equal to the identity.
Take the columns of \(F\) of highest level.
Some row reached by these columns at equal level is reached exactly once among them, using the end of a finite set along a path or a single edge.
No column of lower level, and no strictly decreasing edge from a highest column, can reach this row.
This proves the unique product assertion and excludes a right annihilator with that support over any division ring.

For the other outcome, normalize the homogeneous terms by left multiplication by the inverse of the term of degree one, obtaining \(1+X+Y\) with degrees \(1,x,y\), respectively.
Here degree one denotes the identity group element.
If a nonzero finite vector in the crossed product were killed on the left by this sum, its highest columns would solve the homogeneous equations on the selected bipartite graph at that level.
Each single edge forces its incident value to be zero.
Around a cycle the first matching in (1) is invertible, and following the second forward and the first backward gives the successive left multipliers
\[
                        Y^{-1}X,\qquad Y^{-1},\qquad X,\qquad Y
\]
from column zero, with a minus sign from each row equation.
The same computation as in [C1495](Yin_C_A1495_v1.md#the-two-permutations) works directly on the homogeneous summands at actual group sites, with no change of the order of factors.
The return \(Y X Y^{-2}X\) has degree one.
If it differs from one, its difference from one is invertible in the division ring, so again every value vanishes.

Otherwise \(X Y X=Y^2\), and direct multiplication gives
\[
                        (Y-1)(1+X+Y)=(1+X)(YX-1).                   \tag{2}
\]
The two binomials on the right have injective left multiplication on finite sums.
Indeed a nonzero annihilated vector would have finite nonempty support invariant under left translation by \(x\) or \(yx\), respectively.
Both have infinite order, since \(yx=1\) would make \(Q\) cyclic in the relation case and \(xyx=y^2\) would then give \(x^3=1\).
This contradiction concludes the proof for right annihilators.
Multiplying on either side by homogeneous units for normalization preserves the conclusion.

The opposite crossed product is again a crossed product over a division ring, graded by the same group after inverting degrees.
The inverse labels still generate \(Q\), with the same planar image condition.
The proved result for them excludes left annihilators.
In an ambient group, left multiplication separates over the right cosets of \(Q\), each identified with the smaller crossed product by right multiplication by a homogeneous unit.
For the other side apply the same argument to the opposite ring.

## Current assessment

[Selected decision](#decision-reviewed-planar-images)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:57 |
| status | open |
| reason | The geometric equivalence, support comparison and two-sided crossed product argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Planar image characterization, leading edges on a finite cover, unique product outside the indicated obstruction, and absence of either annihilator for three terms in a crossed product over a division ring. |
| argument | [Argument](#argument) | Use a finite quotient cocycle, recover the actual edge selections, examine a highest finite support and factor the trinomial when the weighted return equals one. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Eigencharacter and score realization, with the coincident case explained here. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Optimal edge selection by potentials and non-generating differences. |
| dependency | [C1494](Yin_C_A1494_v1.md#decision-reviewed-generating-difference) | Generating differences in even order. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Two permutations and the complete return at order six. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Real levels for any finite-index character and return word convention. |
| dependency | [C1497](Yin_C_A1497_v1.md#decision-reviewed-dihedral-covers) | Dihedral selection including the cases reducing to abelian covers. |

### Decision reviewed-planar-images

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:00 |
| status | proved |
| reason | I accept the proof. Projecting the kernel classes gives the planar cocycle. The highest occupied levels exclude annihilators outside the exceptional cycle, whose weighted identity yields a product of two injective binomials even with twisted coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Planar image characterization, leading edges on a finite cover, unique product outside the indicated obstruction, and absence of either annihilator for three terms in a crossed product over a division ring. |
| argument | [Argument](#argument) | Use a finite quotient cocycle, recover the actual edge selections, examine a highest finite support and factor the trinomial when the weighted return equals one. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Eigencharacter and score realization, with the coincident case explained here. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Optimal edge selection by potentials and non-generating differences. |
| dependency | [C1494](Yin_C_A1494_v1.md#decision-reviewed-generating-difference) | Generating differences in even order. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Two permutations and the complete return at order six. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Real levels for any finite-index character and return word convention. |
| dependency | [C1497](Yin_C_A1497_v1.md#decision-reviewed-dihedral-covers) | Dihedral selection including the cases reducing to abelian covers. |
| review | [R1457](../audits/reviews/Yin_R_A1457_v1.md#finding) | Independent inspection of both directions of the equivalence, the selections, uniqueness at a finite support, both annihilator assertions and the cited interfaces. |
