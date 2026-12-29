---
author: Yin
---

# Rational column configurations in the tensor square of a scalar zero divisor

On 29 December 2026 UTC I continued [S10](../strategies/Yin_S_A0010.md#route) for Yin on [A0002](../tasks/Yin_T_A0002_v2.md#contract).
[C2381](Yin_C_A2381_v1.md#statement) uses a tensor cube and explains why just taking the product of two circuits cannot suffice.
Here the second list of columns supplies many linear functionals, each vanishing on a hyperplane spanned by columns of that list.
A single circuit in the first factor allows all these functionals to be used together.
This works for every witness in the torsion-free amenable problem.

## Statement

Let \(G\) be torsion-free amenable, and \(0\ne x\in\mathbb C[G]\).
Use the columns \((xg)\otimes(xh)\) with distinct labels \((g,h)\in G^2\).
A minor retains some labels in a finite restriction after quotient by the span of a disjoint independent set of labels.
Compare configurations up to isomorphism of their complex spans and independent nonzero rescaling of the columns, keeping any zero columns.

The following conditions are equivalent.

1. \(x\) has a nonzero right annihilator in \(\mathbb C[G]\).
2. Every finite rational matrix occurs as a column configuration of a minor of this tensor square.
3. For every \(h\ge3\) some minor gives \(h\) pairwise independent columns spanning dimension two.
4. Some minor has a dependent list of columns.

For an integral \(m\)-by-\(n\) target \(A=(a_{ij})\), put
\[
  L=1+m+n+\sum_{a_{ij}\ne0}\big(1+\lfloor\log_2 |a_{ij}|\rfloor\big),
                  \qquad W=L\log(2L).
\]
Under condition 1 one can obtain \([I_m\mid A]\) using \(O(W)\) labels in each factor and hence \(O(W^2)\) columns in total, including the contracted set.
The labels in each factor have length \(O(W)\) in a fixed finitely generated subgroup.
The constants can depend on \(x,G\).
This does not prescribe integral representatives for a simultaneous reduction modulo primes.

There is also a projection version.
Let \(G\) be countable torsion-free amenable, \(P\) a nonzero orthogonal projection different from the identity on \(\ell^2(G)\) commuting with all right translations.
Suppose finite vectors are dense in both its range and kernel, where finite means finitely supported.
Then condition 2 holds for columns \(p_g\otimes p_h\), where \(p_g=P\delta_g\), even restricting both labels to any one component \(Ht\), where
\(H=\langle\operatorname{supp}P\delta_1\rangle\).
In this version we assert existence without size bounds.

## Argument

### Passing from hyperplanes to a tensor product

All spans and linear functionals in finite configurations are algebraic over \(\mathbb C\).
For a finite list \(Y=(y_g)_{g\in E}\) with span \(D\), allow as columns in \(D^*\) any nonzero functionals \(\ell\) whose kernel is spanned by a subset of the list.
We may repeat them as often as needed.
A list of \(h\) such functionals \(\ell_i\) gives the following minor of the product of a circuit of length \(h+1\) and \(Y\).
A circuit is a minimal dependent list.

Rescale the circuit as \(c_1,\ldots,c_h,c_0\) with the first \(h\) independent and \(c_0=\sum_i c_i\).
In each \(c_i\otimes D\), \(1\le i\le h\), contract columns spanning \(c_i\otimes\ker\ell_i\).
Keep one column per such \(i\) with nonzero image, scaling it to be the coordinate vector.
Contract also a spanning list for \(c_0\otimes D\).
The result is the coordinate list in
\[
              \mathbb C^h/\{(\ell_i(v))_{i=1}^h:v\in D\}.                 \tag{1}
\]
It suffices to contract a basis from all the specified contraction columns.
Successive contractions in quotients can likewise be replaced by one independent contraction, as in [C2381](Yin_C_A2381_v1.md#three-circuits).
If the circuit is longer, first contract the product of its unused basis elements with a basis of \(D\), shortening the sum in the remaining quotient.

The configuration (1) is dual to the list of functionals.
We use linear duality with the ordinary bilinear pairing, so the row space of a dual list is the annihilator of the row space of the original.
This description respects rescaling, with inverse scalars on the dual list.
It exchanges restriction and contraction, by the annihilator of a coordinate projection or of its kernel, as in [C2223](Yin_C_A2223_v1.md#column-configurations-and-finite-restrictions).
More explicitly, a relation on some of the original columns modulo the deleted coordinates is a restriction of a full relation if those coordinates are contracted, and a relation extended by zero if they are discarded.
Thus obtaining any given configuration as a minor of the functionals obtains its dual as a minor of the tensor product.

It will suffice to make \([I_n\mid -A^{\mathsf T}]\) from functionals, since the dual in the corresponding order is \([A\mid I_m]\).
We can clear denominators of an arbitrary rational matrix column by column and discard the auxiliary identity.
There is one more convenient contraction.
For an independent subset of labels \(T\subseteq E\), project the functionals to their values on these labels.
The kernel of this restriction map is spanned by allowed functionals, namely the dual coordinates outside \(T\) for any basis extending \(T\) from \(Y\).
These can be included and contracted at a cost of at most \(|E|\) columns.
In particular the individual coordinate vectors on \(T\) are available, also with repetitions.

### Two connected lists

Work in the projection setting and use the component \(H\), translating at the end.
Let \(q_g=(1-P)\delta_g\), and use \(M,N\) for the lists \(p_g,q_g\) on \(H\).
Use the following facts from [C2223](Yin_C_A2223_v1.md#infinite-sides-and-small-separations).
Both lists are connected, meaning that every two labels can be joined by a finite chain of overlapping circuits.
Finite relations of \(M,N\) respectively are the finite vectors in the kernel and range of \(P\) on the component.
These spaces are dense there, and neither has a nonzero vector supported on a right coset of a cyclic subgroup.
For each finite vector \(u\) in the range, the linear functional \(p_g\mapsto\langle u,p_g\rangle=\overline{u_g}\) is available on the span, with inner product linear in its second variable.
The same applies to the kernel and \(q_g\).
Such finite vectors detect every finite rank in the respective list, by density and finite dimensionality.
In particular for a fixed finite set of labels a finite collection of these functionals is injective jointly on its span.

Each list has circuits of arbitrarily large size.
Indeed, in a connected list two labels lie on a common circuit in any given finite chain joining them, by [the basis graph argument in C2381](Yin_C_A2381_v1.md#circuits-of-controlled-size).
Choose pairs consisting of the identity and a label escaping every finite subset of \(H\).
If the circuit lengths stayed bounded, pass to a subsequence of fixed length and enumerate the sites starting with the identity.
Pass further so that each position is constant or escapes every finite set.
The constant positions form a nonempty proper sublist, linearly independent since it is part of a circuit.
Finitely many detecting functionals on it vanish on all escaping columns eventually, contradicting the circuit relation.
This supplies the first factor of (1).

We need the following consequence in the second factor.
If \(D_0\) is the support of a circuit relation of \(N\), the conjugate of this relation gives an allowed functional on \(M\) restricted to some fixed finite \(E_0\supseteq D_0\) and on every larger finite restriction.
Indeed by [C2223 at (2)](Yin_C_A2223_v1.md#column-configurations-and-finite-restrictions), on \(D_0\) all restrictions of finite kernel vectors of \(P\) are already spanned by restrictions of such vectors supported in some \(E_0\).
A functional on the finite list vanishing off \(D_0\) therefore gives, after conjugation and extension by zero, a vector orthogonal to the entire kernel by density.
It must be a multiple of the original circuit relation by minimality.
Thus columns off \(D_0\) span a hyperplane, as required.

### Three separated sites in one relation

Fix a circuit \(B\) of \(N\) containing the identity and put \(J=\langle BB^{-1}\rangle\le H\).
It is finitely generated and noncyclic.
Use the Cayley graph on \(J\) with left steps \(BB^{-1}\) and right translations as isometries.
Any two labels of \(J\) are joined by translates of \(B\) inside \(J\).
Consequently for any separation distance \(s\) there is one circuit of \(N\) inside \(J\) containing three labels at pairwise distances greater than \(s\).
In fact take circuits in \(J\) through the identity and points arbitrarily far away.
The preceding argument gives unbounded lengths, whereas two balls of radius \(s\) have bounded total cardinality.

We specify how much separation is needed.
For each generator step from \(1\) to \(b\ne1\) in \(J\), choose a finite chain of circuits of \(M\) joining the two labels in \(H\).
Fix a finite set of detecting functionals on this chain as above.
There exists \(R\) so large that the supports of all the detecting functionals intersect \(J\) only in the ball of radius \(R\) about \(1\).
Include also a functional detecting \(p_1\).
After right translation to a step starting at \(j\in J\), its whole chain therefore retains its relations and independence structure under contraction of any labels of \(J\) outside that ball about \(j\).
Indeed the detecting functionals annihilate their span, so the projection to the quotient is injective on the chain span.
This works for the algebraic span of infinitely many contracted columns as well.

The complement of the radius \(R\) ball in \(J\) has a unique infinite component.
Here we use [the argument on almost invariant subsets in C2223](Yin_C_A2223_v1.md#infinite-sides-and-small-separations), which applies to a finitely generated noncyclic torsion-free amenable group.
Each complementary component is almost invariant under every left generator since its edge boundary is finite.
There are finitely many components by local finiteness, and each is finite or cofinite by that argument.
Fill in all finite components to get a finite set \(K\) containing the ball.
Any two of its outer neighbors can be joined outside \(K\).
Choose such paths for all pairs, and take \(R_1\ge R\) bounding the distance to \(1\) on \(K\), its neighbors and the paths.
Choose \(s>2R_1+2\).

Let \(\mathcal T\subseteq J\) be any set of sites separated pairwise by more than \(s\).
Its \(p\)-columns are independent by the translated detector at one site.
For any two distinct \(p,q\in\mathcal T\), take a graph path between them.
It can be changed to avoid \(Kj\) for all \(j\in\mathcal T\setminus\{p,q\}\).
Each time the path meets such a set, replace the part between the outside neighbors at the first entrance and last exit by a chosen translated detour.
The detour cannot meet another forbidden set by separation, and only finitely many replacements are needed.
Each step now contributes its translated chain in \(M\) surviving the contraction of the other sites.
The basis graph argument gives a circuit through \(p,q\) in the quotient by all these other sites, using only labels of the chains.

### Functionals on a periodic set

Use a circuit \(D_0\) of \(N\) in \(J\) with three such separated labels \(t_1,t_2,t_3\).
Take a sufficiently high positive power \(h\) of a fixed nonidentity element of \(J\).
Then
\[
               \mathcal T=\{t_a h^j:1\le a\le3,\ j\in\mathbb Z\}
\]
is separated as above, and all \(D_0h^j\) are disjoint.
Indeed powers escape finite sets by torsion-freeness, and there are only finitely many offsets to consider.
Call \(j\) the address and \(a\) the position within it.

Take the finite subset \(T\) on addresses \(0,\ldots,P_0-1\).
Write \(e_{a,j}\) for its coordinate vectors.
On restriction to these labels we have the following allowed functionals from a **single** finite list \(Y\) of \(M\)-columns.

* At each address we have \(\sum_{a=1}^3 b_a e_{a,j}\) with fixed \(b_a\ne0\), by the functional on \(D_0\) and its translates.
* For every chosen pair of distinct sites \((a,j),(b,l)\) we have
  \[
                 e_{a,j}-c_{ab,l-j} e_{b,l},\qquad c_{ab,l-j}\ne0 .        \tag{2}
  \]
  The same coefficient can be used at every translate of the pair.
* We may take the number of columns of \(Y\) to be \(O(P_0)\), with word lengths \(O(P_0)\) in a fixed finitely generated subgroup, even when all pairs are requested.

For (2), first use the circuit through the two sites after contracting all other sites of \(\mathcal T\).
In the quotient, modulo the span of the remaining members of that circuit, the two selected columns are proportional and nonzero.
A finite relation witnessing this uses only finitely many of the contracted sites.
Include those sites and the chain labels in \(Y\), as well as \(T\).
The same proportionality holds modulo the columns of the remaining circuit members and these other sites, including \(T\) off the pair.
Neither endpoint can vanish there by the nonvanishing after the full contraction and the circuit quotient.
Extend a basis of the subspace being factored out, together with the first endpoint, to a basis from \(Y\).
Omitting that endpoint gives a hyperplane missing it.
It misses the second one as well.
Its defining functional gives (2) with the ratio fixed by the relation.
Right translates by powers of \(h\) preserve \(\mathcal T\) and the representation, so choose the relation by translating one per ordered pair of positions and address difference.

Here are the size details for this simultaneous choice.
For \(j\le l\) the original path can follow fixed paths between \(t_a\) and \(1\), between \(1\) and \(h\), and from \(1\) to \(t_b\), translated by \(h^i\) for \(j\le i\le l\).
Use the reverse direction as needed.
The detours have bounded radius about the path being replaced, since every center whose set is met lies within \(R_1\) of the original path and no new forbidden set is met.
Thus all chain labels lie in translates \(F h^i\) with \(F\subset H\) fixed finite and \(\min(j,l)\le i\le\max(j,l)\).
Any extra site of \(\mathcal T\) occurring with nonzero coefficient in a witnessing relation must have a translate of the single-site detector meeting a chain label.
The translated detector is nonzero at its own site and zero on all other sites of \(\mathcal T\).
It follows by applying it to the relation that these extra labels also lie in such translates after enlarging \(F\) by a fixed finite set.
Include \(E_0\) in \(F\) to cover the first type of functional.
This proves the size assertion by taking all the indicated translates with \(0\le i<P_0\).
The paired functionals may have additional nonzero coordinates off \(T\), which disappear in the restriction to \(T\).

### Removing the coefficients from the connections

Take \(P_0=2^d\), with \(d\ge2\), and use \(u_j=e_{1,j}\) as the vertex at the binary address \(j\).
Along every cube edge which changes bit \(k\) from zero to one, (2) gives
\[
                    u_j-c_k u_{j+2^k},\qquad c_k=c_{11,2^k}.
\]
Define \(w_j=\gamma_j u_j\) with \(\gamma_j=\prod_{k:\,j_k=1} c_k\), using bits \(j_k\) starting at the least significant bit.
Each edge column is proportional to the difference of the two \(w\)'s.
Thus we can identify the corresponding \(w\)'s in any connected set by contracting the edges of a tree on that set.
We can also set any chosen \(w\) equal to zero using a coordinate column.

Use addresses \(j\equiv0\bmod4\) for relations.
For \(a=2,3\) contract a pair column \(e_{a,j}-d_a u_{j+a-1}\) from (2), with coefficients \(d_a\) independent of \(j\).
The triple then becomes, up to scale,
\[
                     w_j+\alpha w_{j+1}+\beta w_{j+2} ,                 \tag{3}
\]
with \(\alpha=b_2d_2/(b_1 c_0)\) and \(\beta=b_3d_3/(b_1 c_1)\) fixed nonzero.
Here \(c_0,c_1\) refer to the first two bit changes.
These contractions only eliminate the separate variables \(e_{2,j},e_{3,j}\).
Other addresses retain their vertex variables.
We now need only identifications of equal variables and (3).

For example the relation \(x=y+z\) can be imposed by
\[
           x+\alpha v+\beta w=0,\qquad
           y+\alpha v=0,\qquad z+\beta w=0 ,
\]
using fresh \(v,w\) and setting the missing terms to zero in two copies of (3).
Eliminating \(v,w\) proves this gives exactly the desired quotient.
Changing which variable is the sum allows subtraction as well.
This avoids any arithmetic condition on the nonzero weights.

Use the [short additive presentation in C2384](Yin_C_A2384_v1.md#relations-with-at-most-three-terms) for the desired integer matrix with its identity block.
This part uses just formal generators.
Starting with the input basis, take successive doublings up to the largest required binary place for each input.
Use the signed binary digits to form the outputs by successive additions or subtractions from zero.
There are \(O(L)\) occurrences, including the distinguished single occurrences for input and output columns.
This also works for the negative transpose used after (1).
Replacing each operation by at most three copies of (3) still uses \(O(L)\) occurrences.
Every occurrence gets its own vertex, including repeated uses of one symbol in a doubling.
Each copy of (3) gets the first three vertices in one block of four.
For a distinguished occurrence reserve a separate block with a single coordinate column to keep.
Use separate slots for every zero to be imposed.
Up to free unused variables the quotient after identification of all occurrences of each symbol is exactly the required presentation, since each new symbol is eliminated by its own definition.

### Paths in the cube

We give details to ensure the identifications can be made with the prescribed positions in the blocks.
For comparison [Benjamini, Kalifa and Tzalik, Theorem A and Section 3](../audits/literature/BKT26/readme.md#yin) use permutations of boxes to give general minor universality of the hypercube on the scale of \(2^d/d\) edges.
We adapt the [connection of occurrences in C2384](Yin_C_A2384_v1.md#connecting-occurrences) directly to the cube.

Take \(p\ge2\) minimal so \(2^p\) vertices accommodate all the blocks.
Use these low \(p\) bits for the position, the next \(l\) bits for the layer, with \(2^l\) the least power of two at least \(2p\), and four more bits.
Thus \(P_0=2^{p+l+4}=O(W)\).
All original blocks use layer zero and the four extra bits zero.
In particular \(j+1,j+2\) in (3) stay in the same block.

For each symbol order its occurrences and direct a path along them.
The required arrows form a partial permutation of the positions, since each position occurs as a source and as a target at most once.
Complete to a permutation.
Use the [Beneš decomposition in C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) to perform it in \(2p-1\) steps, each swapping disjoint pairs differing at one specified bit, with other positions fixed.
Pad with idle steps to \(2^l\).
Order the layers cyclically starting at zero with successive layers differing in one bit, using the reflected binary sequence.
Indeed append the reversed list with new leading bit one to the list with new leading bit zero, starting with \(0,1\).
The end and start still differ in one bit.

In a step, a fixed position moves directly to the next layer.
For a swapped position choose one of the four extra bits according to the parity of the step number and the **starting** value of the bit to be changed.
Turn it on, change the position bit, move to the next layer and turn the extra bit off.
Within a swapped pair the two paths use different extra bits.
Distinct pairs use disjoint position sets, and incoming and outgoing detours at any layer have opposite parities, including at the return to zero.
Thus the permutation paths have disjoint internal vertices and meet layer zero with extra bits zero only at their endpoints.
Use only the paths for required arrows.
Contracting their edge columns identifies exactly the intended occurrences.
The internal vertices contribute no further relations, since only the selected edge columns use them.
No unused cube edge has to be retained.

### Returning to the original columns

The functionals needed for all the paths, (3), the zeros and the distinguished outputs number \(O(W)\).
The extra functionals implementing restriction to \(T\) number \(O(W)\) too.
The full list \(Y\) has size \(O(W)\).
Use (1) with one sufficiently long circuit of \(M\).
The duality there gives the desired configuration as a minor in the product of two lists of the original columns, including repeated or zero columns of the target under distinct labels.
Any dependent set of prescribed contraction columns can be reduced to a basis of its span without changing the retained images.
This proves the projection assertion.

For \(x\) with a nonzero right annihilator first restrict to a countable subgroup containing its support and that of a witness.
Take \(P\) to be the initial projection of left multiplication by \(x\).
It is nonzero and proper.
Its range has dense finite vectors from \(x^*\mathbb C[G]\), and the kernel has dense finite vectors by [C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs).
The linear map \(p_g\mapsto xg\) is an isomorphism of algebraic spans, since \(x\) is injective on the range of \(P\).
Its tensor square gives the required column identification.
By [the circuit size bound of C2381](Yin_C_A2381_v1.md#circuits-of-controlled-size) we may choose the first circuit with length at least the required length and size and word lengths \(O(W)\) in a fixed finitely generated subgroup.
The second factor already has these bounds.
Together this gives the stated size estimate.

Condition 2 implies 3 by taking distinct rational slopes, and 3 implies 4.
Without a nonzero right annihilator the columns \(xg\) are independent.
The tensor products are then independent and stay independent under every allowed minor operation.
This proves the equivalence.

## Current assessment

[Selected decision](#decision-reviewed-tensor-square)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:30 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor square universality, equivalences, size bounds and the projection version. |
| argument | [Argument](#argument) | Hyperplane functionals, connected components, finite paths past other sites, unweighted cube edges, the additive presentation, disjoint paths and duality. |
| dependency | [C2223](Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Dual restrictions, finite vector detection, connectivity and the conclusion about almost invariant subsets on finitely generated noncyclic subgroups. |
| dependency | [C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) | Density of finite vectors in the scalar kernel. |
| dependency | [C2381](Yin_C_A2381_v1.md#decision-reviewed-tensor-circuits) | Common circuits via a basis graph, quantitative length for the first factor and composition of contractions. |
| dependency | [C2384](Yin_C_A2384_v1.md#relations-with-at-most-three-terms) | Formal additive presentation and occurrence paths only, independent of its auxiliary group. |
| dependency | [C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Layered decomposition of a binary permutation. |
| support | [BKT26](../audits/literature/BKT26/readme.md#yin) | Comparison with general graph minor universality of hypercubes. |

### Decision reviewed-tensor-square

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:37 |
| status | proved |
| reason | Finite detectors preserve circuits past the other periodic sites. Rescaling along cube edges yields the same addition relation in each block. R2434 verifies all assertions including the explicit scope of the size bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor square universality, equivalences, size bounds and the projection version. |
| argument | [Argument](#argument) | Hyperplane functionals, connected components, finite paths past other sites, unweighted cube edges, the additive presentation, disjoint paths and duality. |
| dependency | [C2223](Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Dual restrictions, finite vector detection, connectivity and the conclusion about almost invariant subsets on finitely generated noncyclic subgroups. |
| dependency | [C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) | Density of finite vectors in the scalar kernel. |
| dependency | [C2381](Yin_C_A2381_v1.md#decision-reviewed-tensor-circuits) | Common circuits via a basis graph, quantitative length for the first factor and composition of contractions. |
| dependency | [C2384](Yin_C_A2384_v1.md#relations-with-at-most-three-terms) | Formal additive presentation and occurrence paths only, independent of its auxiliary group. |
| dependency | [C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Layered decomposition of a binary permutation. |
| support | [BKT26](../audits/literature/BKT26/readme.md#yin) | Comparison with general graph minor universality of hypercubes. |
| review | [R2434](../audits/reviews/Yin_R_A2434_v1.md#finding) | Independent inspection of both directions, the projection assertion, the quantitative construction and the cited interfaces. |
