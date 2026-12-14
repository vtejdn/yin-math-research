---
author: Yin
---

# Independent review of the finite cyclic construction of a two-generator group

## Finding

At 2026-12-14T09:52 UTC I completed the independent mathematical review for Yin of the entire [C589 v1 candidate](../../claims/Yin_C_A0589_v1.md#decision-initial) dated 2026-12-14T09:49 UTC.
Its unfiltered Git blob was `f702f17c84057ea21e066687d4e22267343820f6`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed locator, hash and scope without the development dialogue, author defenses or previous findings on the candidate.
I formed my findings from the candidate, its mathematical inputs and the source passages before consulting the supporting project reviews and a format example.

The [argument](../../claims/Yin_C_A0589_v1.md#argument) establishes all three parts of the [statement](../../claims/Yin_C_A0589_v1.md#statement).
The embedding and algorithms apply to the stated finite markings, including repetition and identity entries.
The rank argument uses the hypothesis on mixed products with repetitions.
This finding concerns the construction and its stated implications only.
It supplies no unconditional resolution of A0001, A0004 or A0006.

### The vertex group and word tests

Both edge maps in (2) are injective since projection to the second factor takes each proposed generator to \(u\).
This applies even when the edge images coincide.
Vertex injectivity and preservation of a nonempty reduced edge sequence follow from the one-vertex case of DW13, arXiv v3, pp. 23 and 25.
On the tree of vertex cosets on p. 26, a finite cyclic subgroup preserves the center of the finite subtree spanned by one orbit.
Even for a central edge, absence of inversion gives a fixed vertex, so the subgroup lies in a conjugate of the original vertex group.
Projection onto the infinite shift and then restriction to the finite product give the torsion assertion for \(J(K)\).

The relation \(v_i u v_i^{-1}=h_i u\) gives \(h_i=[v_i,u]\) with the stated order of the factors.
These equalities eliminate all \(h_i\) by substitution, including in the commutation relations with \(u\).
Thus the indicated presentation of \(W(K)\) needs no additional generators.

For a vertex label \((g,u^r)\), a forward pinch tests \(g=1\) and gives \((h_i^r,u^r)\).
A reverse pinch tests \(g=h_i^r\) and gives \((1,u^r)\).
Combining syllables never increases the sum of absolute exponents, and at most \(\lfloor N/2\rfloor\) pinches occur in any one coordinate.
Thus even an equality test including the comparison word uses at most \(N^2+N\) input letters.
One scan takes at most \(N\) pinch tests, and an unsuccessful scan with stable letters left certifies nonidentity.
Moving the shifts past the occurrences of \(a^{\pm1}\) places at most one letter per occurrence in any coordinate.
Testing the integer displacement and all coordinates therefore takes \(O(M(1+N)^2)\) oracle calls with polynomial additional work in \(M+N\).
This preserves a fixed polynomial exponent up to a fixed change, with a computable factor depending on the marking and the input time bound.
Presentation construction has no such time requirement.

### The embedding and the generating set for the presentation

Every signed difference has absolute value less than \(M/2\).
Its quotient by \(L\) rounds uniquely to \(j-k\), since \(\lvert j^2-k^2\rvert<L/2\).
For a nonzero difference, division of the remainder by \(j-k\) gives \(j+k\).
Consequently two distinct translates overlap at most once.
Conjugation by \(b^{-p_j}\) moves the entry at \(p_j\) to coordinate zero, so (4) has value \(h_i\) there and identity elsewhere.
Its length is at most \(4(p_{i+1}+p_1)+4=O((1+m)^3)\).
These words realize the actual inclusion of \(K\) in one coordinate, and the coordinate maps induced by a marked quotient preserve them and map the two generators onto the two target generators.

For each fixed letter and coordinate \(s\), its two occurrences give distinct translates placing it at \(s\).
If both translates occupied \(t\ne s\), the difference \(t-s\) would occur twice.
Hence every generator of either factor occurs alone in the corresponding pair projection.
The translates are distinct because \(u,v_1,\ldots,v_m\) are all nontrivial and each translate occupies more than one position.

I checked BHMS13, arXiv:1205.6175v1, pp. 2 and 15, including the input and output in Theorem 3.7.
Here \(M\ge2\), the factors have explicit finite presentations when the input does, and the translated tuples are explicit words whose pair projections generate subgroups of index one.
The partial algorithm thus terminates with a presentation on precisely these tuples.
Conjugation by \(b\) cyclically permutes them, giving an automorphism of the presented group.
The conjugation relations move every shift to the right, and projection to \(\mathbb Z\) detects its full exponent even though the action has period \(M\).
When the exponent vanishes, every remaining word representing the identity follows from the relators of \(L_0\).
Eliminating all translates except \(a\) leaves a presentation on \(a,b\).

### Sofic and finite quotients

In CD11, Corollary 3.6 on journal p. 114, take \(t=v_i^{-1}\) and \(\theta(u)=h_i u\).
Intervals tile the infinite cyclic source and give Følner sets.
The vertex remains embedded at each step, so the corollary applies successively.
Finite products use product permutation models, and the shift step uses the finite interval argument of C555 on the finitely many required translates.
Restriction along (4) gives the converse.

For a reduced word, the exclusions to preserve between inverse stable letters are \(g\ne1\) or \(g h_i^{-r}\ne1\).
A product of finitely many separating maps detects them simultaneously, also detecting \(g\) for a vertex word alone if \(g\ne1\).
In its image \(F\), divisibility of \(l\) by every order of \(\bar h_i\) makes \(\bar h_i^r\) independent of the lift of \(r\bmod l\).
Both new edge generators have order \(l\) by the cyclic projection.
No new pinch occurs, and for a vertex word alone the choice of \(l\) also detects a nonzero exponent.
In the finite union of visited vertex orbits the stable-letter translation intertwines entire source and target orbits whenever a pair of endpoints is retained.
The remaining free orbits have equal size and equal count.
Equivariant completion preserves forward and inverse steps and separates the endpoint from the starting point.
For zero shift the same finite quotient of \(W\) in all coordinates respects the cyclic permutation, and nonzero shift survives a suitable cyclic reduction.

Every homomorphism of \(K\) into a sofic group has sofic image \(Q\).
The map onto \(J(Q)\) has exactly the prescribed kernel on \(K\), and \(J(Q)\) is torsion-free whenever \(Q\) is.
For finite \(Q\) take a further finite quotient separating all its nonidentity elements at once.
Conversely every map on \(J(K)\) restricts to \(K\), giving both equalities of intersections.

### Mixed products and traces

Right cosets give copies of the subgroup operator under left convolution, preserving the spectral measure at the identity and the sum trace on matrices.
Restriction therefore preserves both ranks and the omitted-zero logarithm.
For \(I+3M_d(\mathbb Z_3)\), cubing a nonidentity element increases the minimum valuation of its difference from \(I\) by one, and powers prime to three preserve that valuation.
Finite reductions separate points.
Block sums with the transvections \(I+3jE_{12}\) absorb all the extra cyclic vertex factors.
Thus the initial mixed product, with every required copy of each input, has integral ranks by hypothesis.

At one replacement write the vertex as \(L\times P\), with all unchanged factors in \(L\).
In C459 (2) take \(B=L\), \(K=P\) and successively \(A=\langle u\rangle,\langle h_i u\rangle\).
The groups \(P,L\) are sofic at this step, hence all powers of \(L\) have the determinant bound, and both choices of \(A\) are amenable.
This establishes equality of filtrations at both incidences.
The two edge products inherit integral ranks, so their nullity groups are \(\mathbb Z\) and their regular closures are rank closed by C417.
Equation (5) there gives the same nullity group as the single vertex.
Rank is the column count minus nullity.
The identity on \(L\) in the edge map forces the new letter to commute with \(L\), giving the desired direct product and allowing induction.

For each block shift, translate the finite height interval of the matrix to nonnegative heights by a right unitary.
The twisted finite sections in C509 (1) still have entries over the complex group ring of the preceding product.
Their successive rank differences are integers converging to the required rank, hence the limit is integral.
This argument works for each infinite cyclic extension separately, before restricting to the product of the specified subgroups.

On any finite marking of \(H\), tables on increasing balls contain every prefix multiplication for each fixed word eventually.
Injectivity then preserves relations and nonrelations, including after keeping the other marked factors fixed.
Another congruence factor can be included by block sums.
The table images admit separating finite reductions, so \(H\) is sofic and the approximating products satisfy the common bound with \(C=0\) in C476.
Part 3 there applies to each fixed rectangular complex word matrix, giving an integer limit.

I checked ES05, arXiv:math/0408400v2, pp. 16–18, including Theorem 5 and the normalization in Proposition 6.1.
For \(A=B^*B\), the positive singular values in \(A^*A\) are the fourth powers of those in \(B\), with the same trace weights.
Zero padding handles rectangular \(B\).
The repeated column condition on p. 17 is addressed in the source unit, and I also checked the direct permutation argument in C451.
The nonzero eigenvalue product of the finite integral Gram matrix is a positive integer, and upper semicontinuity of the logarithm truncated below with value zero at zero passes the bound to the limit before removing the truncation.
Thus the determinant bound also holds with an arbitrary sofic extra factor, without an assertion of integral ranks for that factor.

I accept the external results at the indicated statements and applications.
I checked the cited passages and the local substitutions, without a new full proof audit of the external theorems or of the effective fibre product theorem underlying BHMS13.
I found no unresolved dependency for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0589_v1.md#decision-initial) | Open decision of 2026-12-14T09:49 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0589_v1.md#statement) | All markings, embeddings, algorithms, quotient and torsion assertions, mixed ranks and determinant bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0589_v1.md#argument) | Whole proof of (1)–(4), pair projections, presentation, oracle complexity, finite paths, both radical identities and all product and limit steps. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form, vertex inclusion and tree action as in [R304 v5](Yin_R_A0304_v5.md#general-prime-finding). |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | ArXiv v3, pp. 23, 25–26, Proposition 3.7, Corollary 3.9, Remark 3.13(ii) and the tree of cosets. |
| [Finding](#finding) | [BHMS13](../../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | ArXiv v1, Theorem 3.7, finite presentations and prescribed tuple set under the pair projection hypothesis. |
| [Finding](#finding) | [CD11](../literature/CD11/Yin_U001.md#hnn-soficity) | Published Corollary 3.6, stable letter orientation and the monotile condition for cyclic edges. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Soficity under products and shifts as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [C562](../../claims/Yin_C_A0562_v1.md#adding-conjugators-in-the-sofic-case) | Product argument for one cyclic HNN step as in [R507](Yin_R_A0507_v1.md#finding). |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Equation (2) with the unchanged factors as coefficients at both incidences, as in [R401](Yin_R_A0401_v1.md#coefficient-descent). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Rank-closed edges and the graph nullity formula (5) as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#the-specified-acting-group) | Level-three valuation, residual finiteness and block sums as in [R501](Yin_R_A0501_v1.md#finding). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Section rank increments in (1) for the complex matrix at every shift, as in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 3 for fixed complex word matrices and the common constant zero, as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, Theorem 5, kernel omission, normalization and the column correction. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Direct permutation verification of the same determinant bound as in [R393](Yin_R_A0393_v1.md#determinants-and-center). |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#the-permutation-model) | Equivariant completion of finite paths as in [R522](Yin_R_A0522_v1.md#finding). |
| [Finding](#finding) | [C579](../../claims/Yin_C_A0579_v1.md#the-sparse-marking) | Single intersection of supports in [R524](Yin_R_A0524_v1.md#finding), with modular differences verified here. |
| [Finding](#finding) | [C580](../../claims/Yin_C_A0580_v1.md#statement) | Definition of the radical as an intersection of kernels. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#statement) | Meaning of finite table embeddings with varying matrix size. |
