---
author: Yin
---

# Independent review of four-point lines and prescribed products for amenable convolution projections

## Finding

At 2026-12-29T02:18 UTC an isolated reviewing agent for Yin checked the entire statement and argument of [C2223 v1 at its initial decision](../../claims/Yin_C_A2223_v1.md#decision-initial).
The reviewer had no role in developing the proof and received the fixed proposal and its mathematical inputs without prior findings, development discussion or author defenses.
The argument establishes all three parts.
In part 1 a single product suffices for each function.
This is an existence assertion.
Rescaling already prevents uniqueness of the factors, and the determinant calculation need not give a unique tensor.

### Separations

The two block projections have strictly positive diagonal entries summing to one, so each block has both nonzero finite spaces by density.
The kernel of the map from coordinates on \(E\) to the span modulo the exterior is precisely the restriction of the finite relation space.
Density identifies its orthogonal complement with the finite vectors on \(E\) in the opposite space.
A basis of this restriction has lifts using finitely many exterior columns, which also suffices for all subsets of \(E\).
This verifies (2), finite duality after contraction and the rank formulas needed for the binary codes.
The cyclic coset obstruction follows from the dense translates of a nonzero Laurent polynomial on each cyclic block, and implies the existence of a finitely generated noncyclic subgroup.

Absence of crossing circuits would split the dense finite relations and hence the projection, contradicting generation by its nonzero entries.
For infinitely many crossings of a fixed circuit with the same split, the diagonal pairing works because pairing \(Pv'\) with a translate of a range vector eliminates \(P\).
Only the two finite supports need to be separated.
The resulting almost invariance is on the left.
Stallings applies to each finitely generated noncyclic subgroup since a nontrivial free product here contains a nonamenable free subgroup.
The finite-index stabilizer acts on the right.
In the virtually cyclic case the transfer is injective on the central cyclic subgroup, so every kernel element has finite order and is trivial.
Thus the chosen right shift has infinitely many orbits, one of them constant, and left almost invariance identifies the two tail values.
Enlarging the subgroup compares any two cosets, while its original finite generating set bounds the number of nonconstant cosets.

In (3) the two cross pairings vanish on the overlap, bounding the four ranks by twice its size.
Whenever the complementary differences have strictly larger value than \(F\), (3) gives a sum strictly above that bound.
For binary restrictions the minimal supports agree on every subset, so the parity test on each union of two translated triples requires no compatible global representation.
The sum of the intersection sizes would be nine.
At size four both codewords must have full support.
At size five the two triples of the larger code meet once, and the other codeword must omit that common site, giving the forbidden smaller four-set.
For size four and sizes at least six the mean overlap bound \((n-1)/2\) is strictly below two and \(n-3\), respectively.
The order \(F^{-1},F\) in the product estimate is correct by inversion of the right coset obstruction.

### Finite minors and the graph obstruction

Finite witnesses for independent vectors in an intersection of spans preserve the upper bound on separation value in a diagonal limit.
The specified labels survive this limit both for the protected circuits and for Seymour's two fixed six-sets.
When shrinking a side meeting the other span in a line, minimality of the expression for a generator makes the contracted subspace disjoint from the retained span.
If the side contains one protected column, its circuit already puts it on the line.
Adding the discarded side back on the side of the line preserves the intersection with the opposite span.
Thus repeated reductions preserve the two required partition bounds and the protected restriction.

The determinant obstruction excludes Fano and duality excludes its dual.
Under the binary assumption Seymour's prescribed separation excludes \(R_{12}\) even in larger restrictions, and the splitter excludes \(R_{10}\) in the constructed 3-connected minors of size greater than ten.
The graphic or cographic conclusion passes down to restrictions, with finite duality giving the graphic alternative for the other configuration when needed.

Endpoint equalities stabilize on each finite set, and the incidence representation computes the same partition values by finite witnesses.
The degree and vertex cut arguments therefore apply even with infinite degrees.
Minimal nonempty sets avoiding single intersections with finite cycles are bonds, since any remaining path joining the ends of a removed edge would give such a cycle.
Deleting a star leaves adjacent edges joined by finite cycles, whereas deleting a bond with edges on both sides disconnects the remaining matroid.
Consequently translations preserve the stars.
A trivial vertex stabilizer would allow at most one incident edge from each endpoint position.
Both endpoint stabilizers are thus infinite, so the disjoint translates of each fixed finite stabilizer subset give sublinear vertex counts along left Følner sets.
This contradicts the positive linear trace bound for either configuration.

### Lifting and applications

Keeping a nonbinary restriction together with the prescribed triple gives exactly Oxley's hypotheses.
In the whirl the two surviving rim directions after contraction are independent by invertibility of the rim, and each avoids the two coordinate directions.
Duality covers the other choice of pair.
For the lift, finite restriction of the dense \(U_0\) gives the full orthogonal complement of the supported relations.
Imposing zeros on the contracted coordinates gives the Hermitian complement of their restrictions.
The second section is supported on the retained and contracted coordinates together, so no invariance of \(U_0\) is required.

In the line case the two images omitting different sites span the sum-zero hyperplane.
The tensor map has a one-dimensional kernel containing no nonzero rank-one matrix, making the determinant on every fiber quadratic with nonzero leading coefficient.
Over \(\mathbb C\) a root gives the required product, allowing the zero tensor for zero.
In the whirl the row killing two rim columns has no zero coordinate, and the indicated two-dimensional space of second factors maps injectively onto the sum-zero plane.
The negative transpose pattern and conjugation interchange the roles for the other triple.

For \(x\) the trace equality gives proper range closure and finite solutions for \(x^*\) are dense by amenability.
The column kernels agree on every finite set.
For a regular closure projection the graph argument uses finite equations valid for countable groups without a finite marking.
The images of the dense finite inputs under both complementary projections are finite and dense in the respective ranges.

### Sources and limits

The recorded theorem statements and locators cover the external uses, including the labelled conclusion of Seymour (9.1) applied in (9.2).
The review used the accepted source units and the product estimate recorded in C103 v2 at their stated scopes.
It checked the project inputs at the interfaces below, including the scope of the graph equations, without reauditing the underlying external proofs or the entirety of the cited Claims.
The comparison with C1092 concerns spans for right ideals.
No Task completion or existence of a nontrivial projection is assessed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2223_v1.md#statement) | All quantifiers, single products for pairs and triples, finite minors and both applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2223_v1.md#argument) | Whole proof from the block configurations to the two applications. |
| [Finding](#finding) | [Sey80](../literature/Sey80/Yin_U001.md#sey80-u001) | Regularity, prescribed separation, splitter and graphic or cographic alternative. |
| [Finding](#finding) | [Oxl87](../literature/Oxl87/Yin_U001.md#oxl87-u001) | Theorem (1.9) and the two bases of the whirl. |
| [Finding](#finding) | [Sta71](../literature/Sta71/Yin_U001.md#ends) | Left almost invariance and splitting for infinitely many ends. |
| [Finding](#finding) | [C103 v2](../../claims/Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Product estimate (5) with the inverse set first. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density of finite kernel vectors and scope of the span comparison. |
| [Finding](#finding) | [C2217](../../claims/Yin_C_A2217_v1.md#decision-reviewed-joint-kernel) | Dense inputs with finite outputs in the amenable graph argument. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Countable group scope of the graph equations used by C2217. |
| [Finding](#finding) | [C1357](../../claims/Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Restriction ranks and overlap argument as extended in C2223. |
