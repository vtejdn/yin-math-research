---
author: Yin
---

# Cyclic differences over amenable groups and scaling with malnormal denominators

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For a simple left denominator on each of two malnormal cyclic subgroups, the scaling obstruction in [C2255](Yin_C_A2255_v1.md#statement) now applies even when the generators generate an amenable subgroup.
The point is that the equations for the product have a common solution within the space of finite sums of fractions.
In the amenable case I obtain this closure from a vanishing result for cocycles with finite support on cosets.

## Statement

### Cocycles on a coset space

Let \(L\) be a finitely generated torsion-free amenable group that is not cyclic.
Let \(D\) be trivial or a malnormal infinite cyclic subgroup of \(L\).
Thus \(D\cap lDl^{-1}=\{1\}\) for \(l\notin D\).
Take any complex vector spaces \(W_x\) for \(x\in L/D\) with a linear action \(\pi\) of \(L\) on their algebraic direct sum \(M\) carrying \(W_x\) onto \(W_{s x}\) under \(s\).
Then
\[
                               H^1(L,M)=0.                            \tag{1}
\]
Explicitly, if \(c(st)=c(s)+\pi_s c(t)\) with every \(c(s)\) supported on finitely many cosets, there is a single \(w\in M\) such that \(c(s)=(1-\pi_s)w\) for every \(s\).

### Closure and the obstruction

Let \(G\) be a countable discrete group with \(R=\mathbb C G\) acting by regular left convolution and let \(U\) be the affiliated algebra.
Take finitely many infinite cyclic subgroups \(J_j=\langle k_j\rangle\) with pairwise trivial intersection.
Let \(V\) consist of finite sums of group-ring elements and terms
\[
                          b(1-\beta k_j)^{-r},\qquad b\in R,
\]
with a prescribed finite set of unit phases \(\beta\) for each \(j\) and \(1\le r\le r(j,\beta)\) integral.
For a finite list \(s_i\ne1\) generating a torsion-free noncyclic subgroup \(L\le G\), suppose every nontrivial \(L\cap xJ_jx^{-1}\), \(x\in G\), is malnormal in \(L\).
This holds in particular if each \(J_j\) is malnormal in \(G\).
For arbitrary unit phases \(\alpha_i\),
\[
         Z\in U,\quad (1-\alpha_i s_i) Z\in V\ \text{for all }i
                           \quad\Longrightarrow\quad Z\in V.          \tag{2}
\]
This statement imposes order one on the left differences only.

In particular let \(g,h\) have infinite order and suppose \(\langle g\rangle,\langle h\rangle\) are malnormal in \(G\) and \(\langle g,h\rangle\) is torsion-free.
For affiliated units
\[
                   P=(1-g)^{-1}b,\qquad Q=(1-h)^{-1}d,\qquad b,d\in R,
\]
we have
\[
             P Q=\lambda Q P,\quad\lambda\in\mathbb C^\times
                             \quad\Longrightarrow\quad|\lambda|=1.    \tag{3}
\]
This rules out the multiplier \(1/64\) under these hypotheses.
It does not settle the determinant bounds for arbitrary torsion-free groups.

## Argument

### Ends of the ambient group

Use edges \(l\) to \(s l\) for a finite symmetric generating set of \(L\).
The group acts by \(l\mapsto l t^{-1}\), \(t\in L\).
The Boolean algebra of sets with finite edge boundary modulo finite sets is the algebra of [Sta71, Yin U001](../audits/literature/Sta71/Yin_U001.md#ends), since it suffices to check a generating set.
Removing a finite connected set leaves finitely many components, and any such boundary can be put in a finite connected set.
Thus its ends are the coherent choices of infinite components under exhaustion by finite connected sets.
Indeed each infinite component contains a ray, and these choices decide membership at infinity for every set with finite boundary.

For the \(L\) of (1) infinitely many ends would give a nontrivial free product by that result of Stallings.
A nonidentity element from each factor would generate a free group of rank two, impossible by amenability.
If the number of ends is finite and at least three, choose a finite connected separator putting them in distinct components.
The finite-index subgroup fixing all ends has a translate of the separator entirely inside any chosen infinite component.
In fact its orbit of a vertex has bounded covering radius and there are vertices arbitrarily far from the cut inside the component.
The old separator together with the other infinite components is connected and misses the new separator, contradicting separation of the remaining ends.

Here are details also useful for two-ended edge groups.
In a finitely generated two-ended group, take a finite connected separator \(B\) with exactly two complementary components \(X_\pm\), both infinite, by absorbing the finite components.
Choose an end-preserving translation \(t\) putting \(t B\) inside \(X_+\).
Then \(B\cup X_-\subset t X_-\), so \(t X_+\subsetneq X_+\).
The difference \(X_+\setminus t X_+\) is finite since it has finite boundary and carries neither end.
The \(t^n B\), \(n\in\mathbb Z\), are pairwise disjoint.
The sets \(t^n X_+\) exhaust the graph as \(n\to-\infty\) and have empty intersection as \(n\to+\infty\).
Otherwise a fixed finite path from \(B\) to a violating vertex would cross infinitely many disjoint separators.
The translates of the finite difference therefore cover the group, proving virtual cyclicity.

A torsion-free virtually infinite cyclic group is cyclic.
Pass to a normal infinite cyclic subgroup of finite index by taking the core.
An element inverting its generator would invert its own nonzero power in the subgroup, so this subgroup is central.
On coset representatives each left multiplication gives a permutation and integer shifts by the central generator.
Summing the shifts gives a homomorphism to \(\mathbb Z\) which is injective on the central subgroup, hence has finite kernel and is injective by torsion-freeness.
It follows that \(L\) in (1) has one end.

### A potential on the Cayley graph

Write \(o=D\), and denote the coordinate at \(o\) by a subscript \(o\).
For a cocycle as in (1), put \(f(l)=c(l^{-1})_o\) in \(W_o\).
We have
\[
 \begin{split}
         f(sl)-f(l)&=(\pi_{l^{-1}}c(s^{-1}))_o,\\
              f(ld)&=c(d^{-1})_o+\pi_{d^{-1}}f(l),\qquad d\in D .
 \end{split}                                                         \tag{4}
\]
Hence all edges of nonzero difference lie over a finite set of vertices and edges of the quotient by right \(D\).
Suppose \(f(l)=a\) off finitely many cosets \(lD\).
There are infinitely many cosets by noncyclicity and the virtual cyclicity argument.
The second identity then shows that the affine maps there fix \(a\).
Define \(w_{lo}=\pi_l(a-f(l))\).
This is well defined by (4), has finite support and gives
\[
                  w_{slo}=\pi_s w_{lo}+c(s)_{slo}
\]
by \(c(s^{-1})=-\pi_{s^{-1}}c(s)\).
Thus it suffices to find this constant, or to solve the cocycle directly.

For \(D\) trivial, the constant exists by one-endedness.
For \(D\) infinite cyclic, take the full subgraph \(B\) on a nonempty finite union of \(D\)-orbits of vertices covering the endpoints of every edge of nonzero difference.
Call a component outside \(B\) large if its projection to the quotient has infinitely many vertices.
This agrees with escaping containment in every \(D\)-invariant subgraph with finite quotient, as the graph is locally finite.
One can work with the vertex complement, since half-open edge portions at \(B\) make no difference to these components.
There are finitely many \(D\)-orbits of components, by considering the edges out of \(B\).
Consequently all components that are not large together project to a finite set.
There is at least one large component.
If there is just one, (4) gives the desired constancy off finitely many cosets.

Suppose there are two large components.
Each contains a ray eventually outside every \(D\)-invariant subgraph with finite quotient.
Indeed, in one large component take vertices at unbounded distances from \(B\), since each bounded neighborhood of \(B\) has finite quotient.
Take shortest paths from \(B\) to those vertices, moving their initial edges into a fixed finite set by right \(D\).
Pass to a subsequence with the same initial edge, so all the moved components coincide.
Local finiteness gives a limiting ray after this edge with distances increasing to infinity.
Undo one of the moves to get the required ray in the original component.
Each ray determines compatible complementary components by its tails, and the two choices differ at \(B\).
Thus the two rays give at least two [coends](../audits/literature/Bow02/Yin_U001.md#coends).
The right action convention here is the usual left action after inversion of vertices.
Since \(D\) is malnormal and infinite cyclic, it is self-commensurating and two-ended.
[Bowditch's Proposition 14.3](../audits/literature/Bow02/Yin_U001.md#the-alternative) applies.

### The two alternatives give a normal abelian subgroup

If \(L\) is virtually a closed surface group, pass to an orientable surface of finite index.
Genus at least two is impossible since killing one generator of each handle gives a surjection to a nonabelian free group.
Genus zero would make \(L\) finite.
In genus one the core of the finite-index abelian group is an infinite normal abelian subgroup.

In the splitting alternative, use the tree of the nontrivial splitting over a two-ended group.
Here a splitting gives an action without inversions or a global fixed vertex, with one orbit of edges and edge stabilizers conjugate to the splitting subgroup.
In the amalgam description the vertices are cosets of the two factors, with a coset of the common subgroup joining the corresponding vertices.
In the HNN description the vertices are cosets of the base group, with an edge between the endpoints given by the two inclusions and the stable letter.
These are the usual tree descriptions of the splitting, where paths without immediate reversals give reduced words.
The edge stabilizers are infinite cyclic by the preceding two-end argument and torsion-freeness.

There is a translation along a line in the tree.
Indeed an automorphism without fixed vertex translates on the line obtained by iterating a minimum displacement segment.
Immediate reversal at the join would give a shorter displacement one step along the segment or an inversion of an edge.
If all elements fixed vertices, the fixed subtrees of the generators would meet pairwise.
For two disjoint fixed subtrees the product translates, as the shortest segment between them continues without reversal under alternately reflecting the segment across its two ends by the respective automorphisms.
More explicitly, for endpoints \(u,v\) fixed by \(a,b\), the segment from \(v\) through \(u\) to \(a v\) has no reversal since \(a\) moves the first edge towards \(v\).
Its iterates under \(ab\) join without reversal since \(b\) moves the first edge from \(v\) towards \(u\).
Finitely many pairwise intersecting subtrees have a common vertex, by taking the farthest of their nearest vertices to a fixed basepoint.
This contradicts the absence of a global fixed vertex.

The conjugates of a translating element have pairwise intersecting sets of endpoints at infinity.
Otherwise take disjoint outward half-trees about the four ends.
Sufficiently high powers of the two translations and their inverses carry the complement of each repelling half-tree into the attracting one, by projection to the axes.
Applying a reduced word to a point outside the four half-trees then shows that the powers freely generate, contrary to amenability.
A pairwise intersecting family of two-element sets either has a common point or consists of the three pairs on a triple.
In the latter case the center of the three ends is fixed, which is impossible.
Thus there is an invariant line or a fixed end.

For an invariant line the kernel of the action on the line is the stabilizer of any edge of it, since an isometry fixing both endpoints of an edge on a line fixes the line pointwise.
For a fixed end, take a ray \(v_0,v_1,\ldots\) to it.
Each group element sends \(v_n\) to \(v_{n+k}\) eventually, with \(k\) depending on the element.
This integer is additive.
The kernel is the increasing union of stabilizers of the successive ray edges, since each such stabilizer fixes the forward tail pointwise.
In either case there is a nontrivial normal abelian subgroup \(A\).
No identification of the splitting subgroup with \(D\) is needed.

### Removing the cocycle on the normal subgroup

We are still in the case of nontrivial \(D\).
We have \(A\cap D=\{1\}\).
Otherwise every element of \(A\) centralizes a nontrivial element of \(D\), so malnormality puts \(A\) inside \(D\), contradicting normality of \(A\) and properness of \(D\).
Thus \(A\) acts freely on \(L/D\) by normality.
It cannot be cyclic since then a nontrivial square in \(D\) would centralize all of \(A\), again putting \(A\) inside \(D\).
Choose \(1\ne r\in A\).
Then \(A/\langle r\rangle\) is infinite by the virtual cyclicity argument.

Choose a basepoint on each \(A\)-orbit and identify its fibers by the action of \(A\), uniquely because the action is free.
The action within each orbit is now just permutation of coordinates.
On each such orbit there is an unrestricted function \(u\) with \(c(a)=(1-\pi_a)u\) there for all \(a\in A\).
Namely, with basepoint \(x\), set \(u(ax)=c(a)_{ax}\) in these coordinates, and use the cocycle identity for \(c(ba)\).

Across all orbits, only finitely many \(\langle r\rangle\)-lines can have a nonconstant \(u\), since \(c(r)\) has finite support.
On each \(A\)-orbit there are infinitely many lines.
For any two lines in it some element of \(A\) sends one to the other, preserving the \(r\)-direction by commutativity.
The two functions agree after this translation except at finitely many points, by the finite support of the corresponding cocycle.
Hence on the orbit all constant lines have a common value and each exceptional line has this value except at finitely many points.
Subtract the respective orbit constants from \(u\).
The result \(w\) belongs to \(M\), and subtracting \((1-\pi_s)w\) from \(c(s)\) gives a cocycle \(c'\) zero on \(A\).
Computing it on \(as=s(s^{-1}as)\) gives \(\pi_a c'(s)=c'(s)\).
There are no nonzero \(A\)-fixed vectors of finite support, so \(c'=0\), proving (1).

### Returning to the fractions

When \(L\) is nonamenable, (2) follows from [C2251, (2)–(3)](Yin_C_A2251_v1.md#closure-under-solving-a-system-of-cyclic-differences).
Suppose \(L\) is amenable.
The space \(V\) is a left \(R\)-module.
If the class of \(Z\) in \(U/V\) is nonzero, the equations of (2) imply that \(\alpha_i\) extend to a character \(\chi:L\to\mathbb T\).
In fact the line generated by this class is invariant with each \(s_i\) acting by \(\alpha_i^{-1}\).
We may therefore use \(\pi_s=\chi(s)s\) acting on \(U\).
The map
\[
                               c(s)=Z-\pi_s Z
\]
is a cocycle with values in \(V\), by the equations on generators.

Modulo \(R\), the space \(V\) is the algebraic direct sum over \(j\) and \(xJ_j\) of the spaces of principal parts on those cosets.
Indeed for a chosen representative \(x\), write each term there as \(x\) times a one-variable Laurent fraction in \(k_j\).
Extract the negative powers of \(1-\beta k_j\) at each prescribed pole.
The remainder is a Laurent polynomial.
Uniqueness modulo \(R\) follows by [separating the top order in C2251](Yin_C_A2251_v1.md#separating-the-top-order) and descending in order.
At each highest order the coefficient vector there is exactly the list of the corresponding scalars on the chosen representatives.
A left translation moves the coset and multiplies the Laurent fraction by a Laurent monomial inside the new coordinates, preserving the space of allowed principal parts modulo polynomials.
The character supplies only a scalar.
Thus each \(L\)-orbit of cosets is a module of the form in (1) with \(D=L\cap xJ_jx^{-1}\).
Only finitely many orbits occur for the cocycle on a generating set, hence on the entire group.

By (1) we may subtract a coboundary given by a lift in \(V\), leaving a cocycle with values in \(R\).
Apply (1) again there on the finitely many relevant \(L\)-orbits of labels, with trivial stabilizer.
We obtain \(w\in V\) with \(Z-w\) fixed by all \(\pi_s\).
But \(1-\chi(s)s\) is invertible in \(U\) for any \(s\ne 1\) in \(L\), by the Haar spectral measure.
This proves (2).

Finally, if \(\langle g\rangle=\langle h\rangle\), (3) is already in [C2255](Yin_C_A2255_v1.md#statement).
Otherwise the subgroups meet trivially, since intersecting nontrivially would force each to normalize a common nontrivial subgroup of the other, contradicting malnormality.
In particular \(L=\langle g,h\rangle\) is noncyclic.
Assuming the relation in (3), take \(Z=PQ\).
Then
\[
                     (1-g)Z=bQ,\qquad (1-h)Z=\lambda dP .
\]
Move the right labels of the numerators through the inverses by conjugation.
The resulting finitely many cyclic subgroups are malnormal and distinct ones meet trivially.
Coincident subgroups use the same generator after \((1-u^{-1})^{-1}=-u(1-u)^{-1}\) if necessary.
Their space \(V\) with phase one and order one satisfies (2).
It follows that \(PQ\) is in this space, so case 3 of C2255 proves (3).

## Current assessment

[Selected decision](#decision-reviewed-amenable-cyclic-differences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:40 |
| status | open |
| reason | Independent verification is pending for the cocycle argument and both consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Vanishing (1), closure (2) and the simple denominator obstruction (3). |
| argument | [Argument](#argument) | Ends, the affine potential, the splitting and normal abelian subgroup, and the two module applications. |
| dependency | [Sta71, Yin U001](../audits/literature/Sta71/Yin_U001.md#ends) | The Boolean algebra of ends and the infinite-ends implication for finitely generated torsion-free groups. |
| dependency | [Bow02, Yin U001](../audits/literature/Bow02/Yin_U001.md#the-alternative) | Coends in Section 1 and the virtual surface or splitting alternative in Proposition 14.3. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation of the highest pole coefficients for all phases, and closure in the nonamenable case. |
| dependency | [C2255](Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | The exclusions for equal cyclic subgroups and for a product in the space of simple fractions. |

### Decision reviewed-amenable-cyclic-differences

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:44 |
| status | proved |
| reason | Finite support follows from the coend alternative and the action of a normal abelian subgroup. Two applications of cocycle vanishing give closure with a first difference on the left. The independent review confirms both steps and the scaling obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Vanishing (1), closure (2) and the simple denominator obstruction (3). |
| argument | [Argument](#argument) | Ends, the affine potential, the splitting and normal abelian subgroup, and the two module applications. |
| dependency | [Sta71, Yin U001](../audits/literature/Sta71/Yin_U001.md#ends) | The Boolean algebra of ends and the infinite-ends implication for finitely generated torsion-free groups. |
| dependency | [Bow02, Yin U001](../audits/literature/Bow02/Yin_U001.md#the-alternative) | Coends in Section 1 and the virtual surface or splitting alternative in Proposition 14.3. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation of the highest pole coefficients for all phases, and closure in the nonamenable case. |
| dependency | [C2255](Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | The exclusions for equal cyclic subgroups and for a product in the space of simple fractions. |
| review | [R2226](../audits/reviews/Yin_R_A2226_v1.md#finding) | The coend and splitting argument, cocycles with arbitrary fibers, and the closure and scaling consequences with the declared inputs. |
