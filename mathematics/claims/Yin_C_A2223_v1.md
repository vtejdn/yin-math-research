---
author: Yin
---

# Four-point lines and prescribed products for amenable convolution projections

On 29 December 2026 UTC a delegated strategy researcher for Yin found how to exclude a binary representation of the translates coming from a shortest zero divisor.
I extended the argument to all projections with dense finite solutions on both sides, removed the finite generation assumption on their components and obtained the conclusions about prescribed pointwise products.
This is a project deduction for [A0002](../tasks/Yin_T_A0002_v2.md#contract) on [S10](../strategies/Yin_S_A0010.md#route).
It uses the finite separations of [Seymour](../audits/literature/Sey80/Yin_U001.md#sey80-u001) and the alternatives for three specified elements of [Oxley](../audits/literature/Oxl87/Yin_U001.md#oxl87-u001).

## Statement

Let \(G\) be a countable torsion-free amenable group and \(P\) a nonzero orthogonal projection different from the identity on \(\ell^2(G)\), commuting with all right translations.
Suppose
\[
  U=P\ell^2(G)\cap\mathbb C[G],\qquad
  V=(1-P)\ell^2(G)\cap\mathbb C[G]
\]
are dense in their respective Hilbert spaces.
Let \(U_0\subseteq U\) be **any** linear subspace with the same closure as \(U\).
Write
\[
                    H=\langle\operatorname{supp}P\delta_1\rangle .
\]
Use any one right coset \(Ht\) of \(H\).
For \(u,v\) we write \(u\odot\bar v\) for the function \(g\mapsto u_g\overline{v_g}\).

1. For **any two different sites** in this coset there is a set \(W\) of four sites of the coset containing them, and two planes \(B\subseteq U_0,\ C\subseteq V\), such that all products \(u\odot\bar v\) with \(u\in B,\ v\in C\) are supported in \(W\).
   Each plane restricts isomorphically to any two coordinates of \(W\).
   The products are exactly the functions on \(W\) of sum zero, with **one product per function**.

2. For **any three different sites** \(X\) of this coset one can realize all sum-zero functions on \(X\), extended by zero, as \(u\odot\bar v\), \(u\in U_0,\ v\in V\).
   Either one \(u\) works for all these functions or one \(v\) does.
   Thus for any three prescribed nonzero values adding to zero, the two supports can be made to intersect in exactly the prescribed triple.

   More precisely, either a four-point configuration as in part 1 contains \(X\), or there are six sites \(W\) in the coset and subspaces \(B\subseteq U_0,\ C\subseteq V\) of dimension three whose products vanish outside \(W\).
   The first and last three sites of \(W\) form two sets, one of which is \(X\).
   Restriction to \(W\) identifies the two spaces with the row space of
   \[
                  [I_3\mid D],\qquad D_{ii}=0,\quad D_{ij}\ne0
                  \ (i\ne j),\qquad \det D\ne0                     \tag{1}
   \]
   and its Hermitian orthogonal complement, respectively.

3. In particular every nonzero \(x\in\mathbb C[G]\) with nonzero right annihilator admits these conclusions for \(P\) the projection onto the closure of \(x\mathbb C[G]\), with
   \[
                       U_0=x\mathbb C[G],\qquad V=\ker x^*\cap\mathbb C[G].
   \]
   The finite column matroid of \(x^*\) on the four sites after contraction of some other finite set is the four-point line.
   Hence the dependencies of the translates cannot all be represented over \(\mathbb F_2\), even allowing an arbitrary change of representation.
   The same conclusions of parts 1–2 hold for every nontrivial scalar projection in the complex regular closure in the affiliated algebra, with \(U_0=U\).

For comparison, [C1092](Yin_C_A1092_v1.md#algebraic-products-and-their-spectra) controls the **span** of products.
Here the two planes in part 1 and the possible extra sites are allowed to depend on the pair.
No bound on the sizes of the individual supports or on the distances to the extra sites is asserted.

## Argument

### Column configurations and finite restrictions

**Definition.**
For a list of columns indexed by a set, its represented matroid specifies which finite sets are linearly independent.
A circuit is a minimal dependent set.
The rank of a finite set is the dimension of its span.
Restriction keeps the specified columns, deletion removes columns and contraction removes columns after taking the quotient by their span.
A finite minor here is obtained by such operations inside a finite restriction.
A binary representation of a finite matroid is any column representation over the field of two elements with the given independence data.
The dual of a finite represented matroid is represented by a matrix whose row space is the annihilator of the original row space, using the ordinary bilinear pairing.
Indeed its bases are the complements of the original bases by elimination.
Over \(\mathbb C\) one may conjugate the representing matrix without changing dependencies, so the Hermitian complement works as well.
Duality exchanges deletion and contraction, as restricting an annihilator corresponds to annihilating the original rows supported on the retained sites.
A graphic representation means that independence is absence of finite graph cycles.
A finite matroid is cographic if its dual is graphic.

The matrix of \(P\) splits over the right cosets of \(H\).
Right translation identifies the blocks.
The density assumptions pass to each block by restriction.
Work on \(H\) and denote the finite parts of the two spaces there by \(U_H,V_H\).
Write \(\rho=\langle P\delta_1,\delta_1\rangle\in(0,1)\).
The two configurations \(M,N\) have columns \(P\delta_g,(1-P)\delta_g\) respectively for \(g\in H\).
Their spaces of finite relations are \(V_H,U_H\).
For \(E\subset H\) finite put
\[
 d(E)=\dim (U_H\cap\mathbb C[E]),\qquad
 d'(E)=\dim (V_H\cap\mathbb C[E]).
\]
Then the two ranks are \(|E|-d'(E)\) and \(|E|-d(E)\).
They are at least \(\rho |E|\) and \((1-\rho)|E|\) by taking traces of the compressions.

For a partition \((A,B)\) of the labels let its value be the dimension of the intersection of the two **algebraic** spans of columns.
For a finite side \(E\) the value in either configuration is
\[
                    \lambda(E)=|E|-d(E)-d'(E).                    \tag{2}
\]
Indeed the span of all columns of \(M\) modulo those off \(E\) has dimension \(|E|-\dim(V_H|_E)=d(E)\), by density and orthogonality.
Subtract this dimension from the rank on \(E\).
Interchange the spaces for \(N\).
The same argument shows that \(N|_E\) is the dual of the minor on \(E\) obtained from \(M\) by contracting the exterior in a sufficiently large finite restriction.
For details, choose a finite \(L\supseteq E\) so restrictions of \(V_H\cap\mathbb C[L]\) to \(E\) span \(V_H|_E\), by finite dimensionality.
The relation space on \(E\) after contracting \(L\setminus E\) is this restricted space, whose orthogonal complement is \(U_H\cap\mathbb C[E]\).
Thus the assertion follows, also with \(M,N\) interchanged.

No nonzero member of either finite space is supported in a right coset of a cyclic subgroup.
In fact its right translates would otherwise span densely in \(\ell^2(H)\), since a nonzero Laurent polynomial on the infinite cyclic group has dense range by Fourier transformation, and a monomial suffices on the trivial group.
In particular the smallest possible nonempty support has at least three elements.
The group \(H\) is infinite and contains a finitely generated noncyclic subgroup.

### Infinite sides and small separations

First, each configuration is connected, meaning that every nontrivial partition has a crossing circuit.
Otherwise every finite relation splits over the parts.
Indeed any finite relation is a sum of circuit relations contained in its support by successive cancellation.
By density, the projection then splits over the parts.
This is impossible because the nonzero matrix entries link each \(g\) to \(sg\) for \(s\in\operatorname{supp}P\delta_1\) and these \(s\) generate \(H\).
In particular every nontrivial partition has positive value.

A partition \((A,B)\) of finite value has only finitely many crossing translates of each fixed circuit in the sense that only finitely many translating elements can give a crossing.
Suppose infinitely many translates of one circuit of \(M\) cross.
Use the same nonempty proper part of this circuit in \(A\) along an infinite subsequence and let \(v'\) be that part of a circuit relation before translation.
Then \(Pv'\ne0\) by circuit minimality, and the translates of \(Pv'\) belong to the intersection of spans.
Pick \(u\in U_H\) with \(\langle v',u\rangle\ne0\) by density.
Taking the translating elements sufficiently far apart in the sense of disjoint translates of the finite union of the two supports, we obtain a diagonal nonsingular pairing of any prescribed size with the corresponding translates of \(u\).
This contradicts finite value.
Use the same proof with \(N\) and \(V_H\).

Consequently \(sA\triangle A\) is finite for every \(s\) that is a difference \(bc^{-1}\) of two sites in a circuit.
Indeed \(cg\) and \(bg\) are in the same part except for finitely many \(g\).
These differences generate \(H\), since otherwise their subgroup's right cosets give a partition with no crossing circuit.
Hence \(A\) is almost invariant under every left translation.

We check that \(A\) is finite or cofinite.
For a finitely generated noncyclic subgroup \(J\le H\), the Boolean algebra of left-almost-invariant subsets modulo finite sets is finite by [Stallings on ends](../audits/literature/Sta71/Yin_U001.md#ends).
Otherwise \(J\) would split as a nontrivial free product and, being torsion-free, contain a free subgroup on two generators, contrary to amenability.
For any such subset \(D\) of \(J\), the stabilizer of its class under right translation thus has finite index.
Pick \(h\ne1\) in this stabilizer.
The subgroup \(\langle h\rangle\) has infinite index in \(J\).
Indeed, were \(J\) virtually cyclic, it would have a normal infinite cyclic subgroup \(Z\) of finite index by taking the core.
An element acting by inversion on \(Z\) would invert its own nonidentity power lying in \(Z\).
Thus \(Z\) is central.
For coset representatives \(t_i\), write \(g t_i=t_{\pi_g(i)}z_i(g)\).
Then \(g\mapsto\prod_i z_i(g)\) is a homomorphism to \(Z\) whose restriction to \(Z\) is a positive power, so it is injective by torsion-freeness and finite index.
This would make \(J\) cyclic.

Since \(D\triangle Dh\) is finite, on the sequences \(gh^n\) there are only finitely many changes in membership altogether, counting each orbit once.
All positive tails have the same value by left almost invariance, and so do all negative tails.
Some orbit is constant, so the two values coincide and \(D\) is finite or cofinite.
Apply this to \(A\) on each right coset of \(J\).
Their eventual values agree, by enlarging \(J\) to a finitely generated subgroup containing any two coset representatives.
Only finitely many cosets can be nonconstant, since the finite generating set of \(J\) sees only finitely many changes in \(A\).
This proves the assertion even for \(H\) not finitely generated.
Thus every partition with two infinite sides has infinite value.

As in [the overlap argument of C1357](Yin_C_A1357_v1.md#overlaps-and-differences), on finite sets \(\lambda\) is submodular by (2), since both subspace dimensions there are supermodular.
If a set \(F\) of size at least two has value one, minimize its size.
Every nonempty overlap \(I=F\cap Fg\) with \(g\ne1\) is proper by torsion-freeness.
It has value at most one by submodularity and positivity on the union, so is a singleton by minimality.
But \(|F|\ge3\) since there is no nonzero vector on two sites.
On \(I\) the ranks of the restrictions of the two spaces supported on \(F\) add up to
\[
             d(F)+d'(F)-d(F\setminus I)-d'(F\setminus I)
                    =|I|+\lambda(F\setminus I)-\lambda(F)>|I|.     \tag{3}
\]
The same holds for \(Fg\).
The two sums together are at most \(2|I|\), since the restrictions coming from opposite spaces on the two different translates are orthogonal on \(I\).
Such an overlap exists using any two different sites in \(F\), a contradiction.
This proves value at least two whenever both sides have at least two sites.

### The extra separation bound in the binary case

Assume every finite restriction of \(M\) is binary.
For every finite \(F\) we get a pair of mutually orthogonal binary codes of lengths \(|F|\) and dimensions \(d(F),d'(F)\).
They have the same minimal nonempty supports as the two complex spaces on \(F\).
Indeed take the restriction to \(L\) in the argument after (2), with \(E=F\), and a binary matrix representing it.
Take its row space and kernel, in each case retaining just vectors supported on \(F\).
For the kernel, dimensions on every subset are determined by the column ranks.
For the rows they are given by total rank minus the rank on the complementary columns in \(L\).
The same formulas in the complex representation give exactly the asserted dimensions on \(F\) and all its subsets.
This proves the minimal support assertion as well.

Every nonzero word has weight at least three.
The two types of codes cannot both have weight-three words even on different sets.
Their supports would give minimal supports in the complex spaces.
Across all right translates of the second, the intersections with the first must have even size by applying binary orthogonality on each union.
Yet the sum of those sizes over the translating elements would be nine.

I claim \(\lambda(F)\ge3\) for every \(F\) of size at least four.
Otherwise take a smallest such \(F\) with \(\lambda(F)=2\) and put \(n=|F|\).
The dimensions of the two codes sum to \(n-2\).

* For \(n=4\) no code can have dimension two since its three nonzero words would have total weight at least nine but at most eight.
  Thus both dimensions are one, and both words have weight four by the preceding prohibition and orthogonality.
  Every proper triple in \(F\) has value three.
* For \(n=5\) a subcode of dimension three is impossible since its total weight would be at least \(21\) and at most \(20\).
  The dimensions are two and one.
  In the first code the three nonzero weights sum to an even integer at most ten and are at least three, so they are \(3,3,4\).
  The second word has weight four since three is forbidden and five would meet a triple oddly.
  It misses the common point of the two triples by orthogonality.
  Its support is therefore that of their sum.
  This four-set supports both spaces, contrary to minimality.

For a nonempty overlap \(I=F\cap Fg\), \(g\ne1\), submodularity gives \(\lambda(I)\le2\) as before.
Thus \(|I|\le3\), and \(|I|\le2\) when \(n=4\).
If \(n\ge6\) and \(|F\setminus I|\ge4\), (3) is again strict by minimality and gives the same contradiction.
For \(n=4\) the same reasoning applies to \(|F\setminus I|=3\).
Thus each nonempty overlap has size at least \(n-3\) for \(n\ge6\), or at least two for \(n=4\).

Since \(F\) supports a nonzero vector in one of the spaces, \(F^{-1}\) is in no left coset of a cyclic subgroup.
Apply the [product set estimate (5) used in C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) with ordered factors \(F^{-1},F\), where \(n\ge4\).
It yields \(|F^{-1}F|\ge2n+1\).
The mean of the nonempty overlaps for \(g\ne1\) is therefore at most \(n(n-1)/(2n)=(n-1)/2\), less than the required minimum.
This proves the claim.

### Keeping specified columns in a finite 3-connected minor

This step also applies without the binary hypothesis.
Fix any finite set of labels.
Enlarge it to a finite union \(F\) of circuits of \(M\), with \(|F|>10\), using connectivity.
There is a finite restriction containing \(F\) such that no partition of value zero separates \(F\) into nonempty parts, and none of value at most one puts at least two elements of \(F\) on each side.
Otherwise along an increasing exhaustion pass to a subsequence of bad partitions of the same kind that stabilizes on each label.
The limiting partition still has the same upper bound on the value, because finitely many independent vectors in an intersection of spans are witnessed on a finite set of columns.
This contradicts the preceding bounds.

From this finite list remove any side of a partition of value zero missing \(F\).
If there is a partition of value one with sides of sizes at least two, let \(Y\) be the side containing all but at most one member of \(F\), and \(Z\) the other.
Replace \(Z\) by a column \(p\) on the common line of the two spans.
If \(Z\) contains \(f\in F\), take \(p=f\), since a circuit in \(F\) puts it in the span of \(Y\).
Otherwise express a generator of the line by a smallest subset of \(Z\), contract all but one of this subset and delete the unused columns of \(Z\).
The contracted span meets the span of \(Y\) trivially by the minimal choice, so this gives the desired minor up to scaling \(p\).
In both operations the restriction on \(F\) remains unchanged.
Every partition after the replacement lifts by putting all of \(Z\) on the side of \(p\), preserving its value since the span of \(Z\) meets the span of \(Y\) only in that line.
For a deleted side of value zero we can put it on either side.
Hence both conditions concerning partitions of \(F\) persist.
Each operation reduces size, giving a 3-connected finite minor with the original restriction on \(F\).

### Excluding the binary representation

Continue for now with the binary hypothesis.
Each finite restriction and minor is also complex representable, so is regular in [Seymour's convention](../audits/literature/Sey80/Yin_U001.md#conventions).
Indeed the Fano configuration is impossible over \(\mathbb C\).
After scaling, use coordinate columns \(e_1,e_2,e_3\) and a fourth column \((1,1,1)\) with all three coordinates nonzero.
The Fano incidences with these columns require the other three columns to be proportional to the three pairwise sums of coordinate columns.
These sums have determinant of modulus two but must be dependent.
Duality excludes the dual configuration too.

No finite restriction has an \(R_{12}\) minor.
Otherwise every larger finite restriction has it on the same twelve elements.
The [prescribed partition result of Seymour](../audits/literature/Sey80/Yin_U001.md#consequences) gives a partition of value two keeping the same six elements on each respective side.
By the preceding diagonal argument this gives a partition on \(H\) of value at most two with both sizes at least six, contradicting the bounds for infinite and finite sides.
Nor can the 3-connected minor constructed above have an \(R_{10}\) minor since it has more than ten elements, by the splitter result at the same reference.
Hence that 3-connected minor is graphic or cographic by (14.2) there.

Both graph classes are closed under taking minors, since deletion and contraction of graph edges implement the corresponding column operations on incidence matrices, and duality exchanges the operations.
Along an exhaustion it follows that every finite restriction of \(M\) is graphic, or every one is cographic.
Indeed one of these alternatives occurs infinitely often for the sets \(F\) kept in the construction.
In the latter case every finite restriction of \(N\) is graphic by (2) and the finite minor description after it.

Neither configuration can be graphic on all finite sets.
To see this, take the indicated representations by finite graphs and encode them by equivalence of endpoints in \(H\times\{0,1\}\), orienting edges arbitrarily.
A diagonal limit along an exhaustion gives a graph on all labels with exactly the specified finite cycles as circuits, since each finite cycle test uses finitely many endpoint equalities.
Use only vertices incident with edges.
It is simple since every circuit has size at least three, and connected by the crossing condition.
Each vertex has degree at least three.
Indeed the star of a vertex has nonzero rank loss upon deletion since the vertex coordinate on incidence columns is supported there.
If the star has one or two edges, the value across this finite set is at most its size minus one.
Here one can compute every partition value in the incidence representation, since it is the supremum of the values on finite subpartitions by finite witnesses.
This contradicts the lower bounds.

Neither a single vertex nor a pair of vertices can disconnect the graph by removal.
Otherwise put the edges meeting one remaining component on one side and all other edges on the other side.
Both sides contain at least two edges by the degree bound.
In the incidence representation the two spans intersect only in sum-zero vectors on the separating vertices, a space of dimension at most one.

We explain why edge permutations preserving finite cycles must permute the vertex stars.
The minimal nonempty edge sets meeting no finite cycle in exactly one edge are the minimal cuts.
Indeed each edge of such a set joins different components after its removal together with the set, since a remaining path would give a forbidden cycle.
The cut of either component is a nonempty subset with the same property.
By minimality it equals the given set, and there are exactly two components.
Conversely a cut with both sides connected is minimal, as retaining even one of its edges connects the sides.
Among these cuts the stars are precisely those whose removal leaves a connected matroid on the remaining edges.
A cut with edges remaining on both sides fails this test.
After removal of a star the graph on the other vertices is connected and has no cut vertex.
Hence two adjacent remaining edges lie on a common finite cycle, by a path avoiding their common vertex, and this gives the test along edge paths.

The right action of \(H\) on labels thus induces a right action on vertices preserving incidence, since different vertices have different stars.
Let \(v,w\) be the endpoints of the edge labelled \(1\).
If a vertex stabilizer were trivial, each of the two endpoint orbits could supply at most one edge incident there, contradicting the degree bound.
All stabilizers are therefore infinite by torsion-freeness.
For finite \(K\) in the stabilizer of \(v\) and a finite left Følner set \(E\),
\[
                             |K|\,|vE|\le |KE|.
\]
Indeed representatives of distinct points of \(vE\) give disjoint subsets of the form \(Kg\).
Let \(E\) follow a Følner sequence and then \(|K|\) increase.
Thus \(|vE|=o(|E|)\) and likewise for \(w\).
The incidence rank on \(E\) is at most \(|vE|+|wE|\), contrary to its positive linear lower bound.
This finishes the binary exclusion.

### Lifting the two finite alternatives

Now keep the three prescribed sites and the labels of one finite nonbinary restriction in a finite 3-connected minor by the construction above.
It is nonbinary because the restriction remains.
Apply [Oxley's Theorem (1.9)](../audits/literature/Oxl87/Yin_U001.md#oxl87-u001) to this minor and the three sites.
It gives a further minor using those sites, either a four-point line or a rank-three whirl with the triple as spokes or rim.
In the whirl the column representation in the spoke basis is (1), with rim columns last, by the triangles and rim independence.
Its dual in the rim basis has the same pattern with the roles reversed, using the negative transpose.

Any two of the three sites in the whirl still lie on a four-point line minor.
In the spoke case retain the first two spokes and contract the rim column on spokes one and three.
The third spoke becomes parallel to the first and can be deleted.
The other two rim columns now have both coordinates nonzero and are independent since the three rim columns were independent before contraction.
For the rim case apply this in the dual and use self-duality of the four-point line.
Thus for a prescribed pair we can start with any third site and obtain a four-point line containing that pair.

To lift a minor on \(W\), write it as the restriction to \(W\cup K\) followed by contraction of \(K\), for disjoint finite sets in the coset.
For a general coset translate the configuration just constructed.
Its relations on \(W\) form the restriction of \(V\cap\mathbb C[W\cup K]\) to \(W\).
Their Hermitian orthogonal complement consists of the restrictions to \(W\) of elements of \(U_0\) vanishing on \(K\).
Indeed the restriction of \(U_0\) to \(W\cup K\) is the entire orthogonal complement of those supported relations by density and finite dimensionality.
The resulting space on \(W\) is the conjugate of the usual row space of a representing matrix.
Conjugating the matrix preserves both patterns under consideration.
Take linear sections of the two restriction maps.
This produces \(B,C\) with all their products supported on \(W\), as required.

In the line case take basis rows \(u_1,u_2\) of \(B\) restricting on the first two sites to the identity.
Each is nonzero at both of the last sites, and the same two-site invertibility holds for \(C\) by duality.
The image of \(u_1\odot\bar C\) is the whole two-dimensional space of sum-zero functions on the three sites other than the second.
Indeed the map is injective on the conjugate space and its image has sum zero.
Similarly \(u_2\) gives the space omitting the first site.
Their sum spans all sum-zero functions.
Consequently the linear map \(B\otimes\bar C\to\mathbb C[W]\) given by pointwise products has a one-dimensional kernel.
A nonzero pure tensor cannot lie in that kernel since each factor has support of size at least three on \(W\).
Identify the tensor space with two-by-two matrices.
A generator of the kernel is invertible, so on each fiber the determinant is a quadratic polynomial with nonzero leading coefficient and has a complex root.
This yields one product, including zero, for every target.
For a prescribed triple use a fixed first factor vanishing on the fourth site.

In (1) suppose the first three sites are prescribed.
Choose a row \(a\) annihilating the first two columns of \(D\).
Any nonzero such \(a\) has all three coordinates nonzero, by the zero pattern.
Use the fixed first factor restricting to \((a,aD)\).
In the conjugated second space take vectors restricting to
\[
                        (-(Db)^{\mathsf T}, b^{\mathsf T})
                       \qquad(b_3=0).
\]
Their products vanish off the prescribed sites and span the sum-zero plane there by injectivity of \(D\) and nonvanishing of the entries of \(a\).
If the last three sites are prescribed, use the dual pattern, interchanging the factors and conjugating the target.
This proves part 2.

### Applications

For the group-ring example, translates of \(x\) give the first dense space by definition.
The nonzero annihilator and equality of initial and final traces ensure a proper nonzero range closure.
The second density follows from [C1092 on finite solutions](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs).
The columns of \(x^*\) have exactly the finite relations of \(M\), so the assertion about contraction follows.
There are only three nonzero directions in dimension two over \(\mathbb F_2\).

For a projection in the regular closure, [the graph argument of C2217](Yin_C_A2217_v1.md#limits-of-the-normalized-traces) gives a dense space of finite inputs whose projected vectors are finite.
Taking the projection and its complement on these inputs gives both required densities.
Thus the conclusions constrain any proposed failure of A0002.
They do not construct a nontrivial projection.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:15 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prescribed pairs, triples, single products and the convolution and regular closure applications. |
| argument | [Argument](#argument) | Connectivity in both size regimes, finite minors, obstruction to a graph representation, nonbinary alternatives and lifting. |
| dependency | [Sey80](../audits/literature/Sey80/Yin_U001.md#sey80-u001) | Regular matroids, the splitter, the separation on designated elements and the graphic or cographic conclusion. |
| dependency | [Oxl87](../audits/literature/Oxl87/Yin_U001.md#oxl87-u001) | Theorem (1.9) on three specified labels of a 3-connected nonbinary matroid. |
| dependency | [Sta71](../audits/literature/Sta71/Yin_U001.md#ends) | Boolean algebra of ends and the infinite-ends splitting for finitely generated torsion-free groups. |
| dependency | [C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Accepted product set estimate (5) with the inverse set first. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density of finite solutions and the comparison with the span of products. |
| dependency | [C2217](Yin_C_A2217_v1.md#decision-reviewed-joint-kernel) | Dense inputs with finite outputs in the amenable regular closure. |
| support | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Restriction ranks and the translate argument for a shortest support, extended here. |

### Decision reviewed-prescribed-products

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:19 |
| status | proved |
| reason | The finite separations, the two graph obstructions and the labelled minors give the required planes. In part 1 one product suffices for each function, with no assertion of uniqueness. R2189 checks both density arguments, the full proof and the uses of the accepted finite theorems. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prescribed pairs, triples, single products and the convolution and regular closure applications. |
| argument | [Argument](#argument) | Connectivity in both size regimes, finite minors, obstruction to a graph representation, nonbinary alternatives and lifting. |
| dependency | [Sey80](../audits/literature/Sey80/Yin_U001.md#sey80-u001) | Regular matroids, the splitter, the separation on designated elements and the graphic or cographic conclusion. |
| dependency | [Oxl87](../audits/literature/Oxl87/Yin_U001.md#oxl87-u001) | Theorem (1.9) on three specified labels of a 3-connected nonbinary matroid. |
| dependency | [Sta71](../audits/literature/Sta71/Yin_U001.md#ends) | Boolean algebra of ends and the infinite-ends splitting for finitely generated torsion-free groups. |
| dependency | [C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Accepted product set estimate (5) with the inverse set first. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density of finite solutions and the comparison with the span of products. |
| dependency | [C2217](Yin_C_A2217_v1.md#decision-reviewed-joint-kernel) | Dense inputs with finite outputs in the amenable regular closure. |
| support | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Restriction ranks and the translate argument for a shortest support, extended here. |
| review | [R2189](../audits/reviews/Yin_R_A2189_v1.md#finding) | Independent inspection of all three assertions, their proofs and the interfaces of the recorded inputs. |
