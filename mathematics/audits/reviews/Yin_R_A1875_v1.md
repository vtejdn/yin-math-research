---
author: Yin
---

# Independent review of the triangle boundary construction in C1910

## Finding

At 2026-12-26T05:22 UTC I found that the full [statement](../../claims/Yin_C_A1910_v1.md#statement) follows from the [argument](../../claims/Yin_C_A1910_v1.md#argument) in [C1910 v1](../../claims/Yin_C_A1910_v1.md#decision-initial), dated 2026-12-26T05:19 UTC.
The unfiltered candidate had Git blob ID `7540750fc2ad6de69314868c05ebeb63b20a15ee`.
I was an isolated reviewing agent for Yin with no part in developing or repairing the proof.
I received the fixed input and scope without development discussion, an author defense or any earlier verdict on this candidate.
I formed my mathematical judgment from the statement, proof, Task contracts and mathematical inputs before checking the selected decisions and review coverage of the six dependencies.
This finding covers the reductions and the example with torsion.
It makes no Task completion judgment.

### The underlying matrix

For \(Y=SXT\), the map \(T^{-1}\) takes the closed spectral space of \(|X|\) for \([0,u]\) isomorphically to a closed invariant subspace on which the norm of \(Y\) is at most \(\|S\|\|T\|u\).
Every nonzero vector in the complementary open upper spectral interval of \(|Y|\) satisfies the strict reverse inequality.
Thus projection to the closed lower interval is injective on the image, and its polar decomposition gives the trace inequality even at an atom.
The kernels correspond exactly, so subtraction and the inverse changes give both positive spectral comparisons.

The division closure is closed under the adjoint, since adjoints preserve the operations generating it.
For a square affiliated unit over it, every initial set of columns has trivial kernel, so each leading Gram block is an affiliated unit.
The successive scalar Schur pivots are therefore units, giving the inverse over the division closure as in [C132](../../claims/Yin_C_A0132_v1.md#argument).
On the support of \(A^*A\) the inverse in the range formula is the affiliated inverse there, and on the kernel the surrounding factors kill the added identity.
This proves the formula by polar decomposition without any closed range assumption.
For the reverse implication the kernel of \(A^*\) is the complement of the range support.
The same calculation applies to \(T^{-1}P\), a bounded matrix over the division closure with kernel projection \(1-P\), and then to the inverse change.
Discarding zero columns removes a known identity block from the kernel projection and leaves the positive distribution unchanged.
This also handles an entirely zero input, for which there need be no disks.

After division by a positive common bound, a coefficient \(r e^{i\theta}\) splits into the two phases with angles \(\theta\pm\arccos(r/2)\).
The copy equations followed by the partial sum equations have a triangular block with unit diagonal.
Eliminating that block by shears recovers the scaled matrix, with one identity pivot per new variable.
The occurrence count in [C482](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) applies also with the first copy identified with the original input.
An intermediate copy is used once apart from its two equality constraints.
A partial sum has just one later use.
With integral coefficients the copy count and the partial sum count are each at most the initial absolute coefficient sum, and formal expansion of the finitely many substitutions bounds both changes without solving a word problem.

### The graph and transported coefficients

At translate \(h\) the term \(cg\) reaches the row cycle indexed by \(gh\), which realizes left convolution and commutes with the right action.
For each fixed occurrence this index runs bijectively through the row translates.
Different occurrences in one row have distinct attachment positions even if their letters agree.
The old graph is triangle-free because each intermediate vertex has two nonadjacent neighbors and deleting all intermediate vertices leaves disjoint squares and isolated vertices.
Successive excursions use distinct intermediate vertices at the base, including at the cyclic join.
Thus \(v_i\ne v_{i+2}\) also holds when an old edge occurs twice in the walk.
It holds for the single square as well.

Two adjacent ring vertices consequently have exactly one common old neighbor.
One ring vertex has exactly two old neighbors, and the center sees just a cycle of length at least four.
These cases exhaust (4), exclude four-cliques and show why repeated visits introduce no further faces.
Each internal edge has two faces.
Path edges have one per traversal and each square edge has one per row occurrence.
At a square vertex there are at most three ordinary visits and at most one extra visit at an attachment, giving degree at most \(3+2\cdot4=11\).
The base and intermediate vertices have degrees at most nine and six.
Ring vertices have degree five and centers have degree at most \(8\cdot3=24\).
Each old edge has a unique cycle or path label, and each new edge and face determines a unique disk label.
Stabilizing such a label fixes its translate, so the action is free even in the presence of torsion.

With outward weights \(c,1\) the coefficient around the square is \(c\).
The two reverse steps cancel the outward chain and the coefficient at the base returns to one.
Ordinary signs use the two directions around the square.
For a single square the scalar is absorbed by scaling its surviving column.
Each edge from a ring vertex to an old vertex specifies the occurrence at which to use the transported coefficient.
The two old neighbors are distinct, and the two consecutive ring vertices at a shared occurrence use the same coefficient there.
The ratios thus give holonomy one on every face.
With the specified face phases a reversed edge contributes the negative of its forward coefficient, so interior terms cancel and summing the faces gives precisely the walk chain.

### Elimination and quantitative bounds

The adjacency graph across internal edges is connected via the central fan, the middle triangles and then the outer triangles.
Choosing all internal representatives in a single lift of each disk makes tree differences ordinary differences after unit row scalings.
Passing between face variables and the root together with these differences uses path sums in the inverse direction.
There are \(3s_j-1\) pivots and a single free coordinate on a disk.
The latter gives zero on every internal row and on the path rows, and gives four identical oriented copies of the original row on the squares after the column scalings.
Subtracting one copy from each of the other three and undoing the preliminary splitting leaves the asserted matrix, extra zero rows and exactly \(a_1+\sum_j(3s_j-1)\) identity pivots.
This proves the trace and projection assertions in (1).

Before these changes the absolute row and column sums are at most three, counting occurrences even if entries combine.
The disk changes and inverses have entries bounded by one on blocks of size at most \(72\).
After the changes the off-diagonal part used to clear the pivots is a compression of the transformed matrix, up to unit phases.
The shear and its inverse therefore have absolute norm bounds, as do the final four-row operations.
The identity pivots give no positive mass below one.
This proves the first comparison in (2), with absolute constants for already sparse signed inputs.
All orbit counts are bounded by the stated linear counts after splitting, using the degree bound for edges and \(3s_j\) faces per disk.
With \(N\) triangle orbits, \(\|B\|_{\ell^1}\le3N\) and \(\|L\|_{\ell^1}\le9N^2\).

### The three tests

For [A0001](../../tasks/Yin_T_A0001_v1.md#contract), rank and nullity sum to the input column count.
The integer shift in (1) gives both implications for weighted graphs on a fixed group.
In [C779](../../claims/Yin_C_A0779_v1.md#a-single-direct-power) the torsion-free case has \(L=1\) in its notation, so the corner is the identity and no conjugacy class condition is needed.
I checked the current direct power argument at this specialization.
The integral tests on the power descend to its smaller powers by inclusion and give division rings in the rational regular closures by the integral support traces.
For a nonzero complex combination of at most the prescribed number of entries, choose a complex basis of their span from that list.
The common bounded left multiplier in C779 preserves independence, so the alternating tensor of the basis is nonzero and hence invertible in the corresponding power.
It annihilates the tensor power of the kernel projection because right multiplication by that projection makes the basis dependent.
The product trace thus forces zero kernel, making the combination an affiliated unit.
For a maximal invertible block of size \(a<r\), the weighted monomial count with \(h=sa\) gives \((a+1)d_h-a d_{h+1}\ge d_h/(h+1)>0\).
The resulting column relation has a nonzero last coefficient, and both that coefficient and any nonzero cleared Schur entry involve at most \(\binom{sr+1}{s}\) terms.
Such an entry would enlarge the block, so the rank is integral.
Finite direct powers preserve torsion-freeness, which suffices for the universal ordinary test.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), [C137](../../claims/Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) takes all finite column counts and finite markings of the fixed group.
Every single-vector witness has finite dimension.
In the reverse direction each entry of the kernel projection uses a row of the relative inverse of \(X^*X\) and a finite enlargement of the marking by the indicated supports.
Hence (1) transfers precisely the complete deletion test, retaining the group and allowing complex weights.

Polar decomposition identifies the positive spectrum of \(BB^*\) with the square of the positive singular values in summed trace, giving \(b_L(u^2)=b_B(u)\) and \(\mathcal P(L)=2\mathcal P(B)\).
For \(I(Y)=\int_0^1 b_Y(t)\,dt/t\) and \(n\) input columns, integrating (2) up to \(1/C\) yields
\[
        I(X)\le I(B)+2n\log C,\qquad
        I(B)\le I(X)+N\log C .
\]
The omitted intervals have the indicated lengths in the logarithmic variable.
The positive log integrals are bounded by column counts times the logarithm of the larger of one and the norm bound.
This transfers individual finiteness and complexity bounds in [A0006](../../tasks/Yin_T_A0006_v2.md#contract), including explicit bounds when supplied.
At bounded integral size and coefficient sum there are only finitely many formal patterns after replacing the support elements by letters.
Conversely a fixed template has bounded size and coefficient sum under evaluation.
For the universal tests the support subgroup suffices by right coset decomposition, preserving the trace at the identity and torsion-freeness when required.

### The threshold in the number of incident triangles

With at most two triangles per edge, any nonzero kernel vector has constant modulus on each connected component of its support and vanishes on infinite components.
One single-face edge or inconsistent transport kills the whole corresponding component.
Otherwise a finite component gives one line, and its stabilizer embeds in the finite permutation group on its faces.
Under torsion-freeness the stabilizer is trivial, so different translates have disjoint support and a component contains at most one face from any orbit.
Summing the squared entries of one normalized vector gives trace one per contributing component orbit.
The projection has finite group support because only pairs of faces in the same finite representative component contribute, with finitely many such components up to translation.
For ordinary signs [C1881 (1)](../../claims/Yin_C_A1881_v1.md#statement) applies on the triangles with trivial stabilizers and total weight \(N\), including zero rows.

The unconditional scalar of [C1114 (1)](../../claims/Yin_C_A1114_v1.md#statement) is positive and injective.
Its construction includes involutions and the embedding preserves the torsion orders.
There is no zero column, so the new \(B\) is injective by (1) and faithfulness.
At \(u=e^{-v}\) the lower bound in (2) uses \(v+\log C\), preserving the exponent \(-1+10^{-10}\) for all sufficiently large \(v\).
Its integral diverges, also for the omitted logarithm of \(L\) by the square relation.
The torsion-free alternative in C1114 is unused.

### Scope of the earlier evidence

I checked the matching findings and bindings in [R166](Yin_R_A0166_v1.md#maximal-rank-fibers), [R167](Yin_R_A0167_v1.md#finite-dimensional-tests), [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), [R731](Yin_R_A0731_v1.md#finding), [R1844](Yin_R_A1844_v1.md#finding) and [R1068](Yin_R_A1068_v1.md#finding).
Restoring the initial selector and omitting the later decision reproduced the recorded proposal blob IDs for C482 and C1114.
The same operation did not reproduce the C779 blob ID in R731, so I relied on the direct check of the current torsion-free argument above for that step.
I used established inputs at their checked scopes, including R1068 for the scalar construction and presentation.
I did not repeat the underlying finite searches or audit all transitive source proofs.
The introductory comparison with Lück supplies no premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1910_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T05:19 UTC and the selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1910_v1.md#statement) | All graph and operator conventions, (1)–(3), complexity, three tests and divergence with torsion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1910_v1.md#argument) | Whole proof including the twists, entire face list, two-sided elimination, both norm bounds, applications and incidence threshold. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Affiliated Gram inversion and passage between kernel and range projections. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All finite matrix sizes and markings for complete deletion on the fixed group. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Copy chains and triangular addition equations with the three-term bound. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | The torsion-free specialization of the single direct power test. |
| [Finding](#finding) | [C1881](../../claims/Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Inequalities (1) for ordinary signed rows and trivial stabilizers. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional integral scalar, injectivity, lower bound (1), finite presentation and torsion orders. |
