---
author: Yin
---

# Two generators with finite presentation, a word algorithm and prescribed sofic quotients on the embedded group

The main agent for Yin developed this construction on 14 December 2026 UTC for [S32](../strategies/Yin_S_A0032.md#a-finitely-presented-replacement), [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
The [sparse marking in C579](Yin_C_A0579_v1.md#the-sparse-marking) allows a word algorithm on a countable union.
Here the input marking is finite.
We use two occurrences of every letter on a finite cyclic set.
One overlap produces a prescribed commutator and the spare occurrence makes every two-coordinate projection surjective.
The [algorithm of Bridson, Howie, Miller and Short](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) then gives a presentation of the base on the specified generators.
The shift still has infinite order.

## Statement

Let \(K\) be a group with an ordered generating tuple \(h_1,\ldots,h_m\), \(m\ge1\).
Allow repetitions and identities.
There is a marked group \(J(K)=\langle a,b\rangle\) with an embedding of \(K\) such that the following hold.

1. The words for the embedded generators depend only on \(m\) and have length \(O((1+m)^3)\).
   The construction takes marked epimorphisms to epimorphisms preserving \(a,b\) and commuting with the embeddings.
   Torsion-freeness is preserved.
   From a finite presentation on the given tuple one can compute a finite presentation on \(a,b\).
   The word problem of \(J(K)\) reduces to that of \(K\) by polynomially many queries of lengths \(O((1+N)^2)\) for an explicit input word of length \(N\).
   In particular a polynomial bound with a fixed exponent and a computable constant for the input groups gives one with the same uniformity for the output groups, allowing a different fixed exponent.
2. The group \(J(K)\) is sofic if and only if \(K\) is sofic, and residually finite if and only if \(K\) is residually finite.
   Every sofic quotient \(Q\) of \(K\) is realized on the embedded \(K\) by a sofic quotient of \(J(K)\), and a torsion-free \(Q\) can be realized this way with torsion-free target.
   In particular
   \[
                   K\cap\operatorname{Rad}_{\rm sof}(J(K))
                              =\operatorname{Rad}_{\rm sof}(K),       \tag{1}
   \]
   using the [common kernel of maps into sofic groups](Yin_C_A0580_v1.md#statement).
   The analogous assertion holds for the intersection of kernels of maps to finite groups.
3. Suppose a family of such \(K\)'s consists of torsion-free sofic groups.
   Assume that every nonempty finite direct product of them, allowing repetitions, has integral complex regular ranks also after multiplication by any subgroup of \(I+3M_d(\mathbb Z_3)\), for every \(d\).
   Then this still holds after adjoining all the \(J(K)\)'s to the family.
   One may also take an extra group \(H\) whose every finite multiplication table embeds in one of those matrix groups, with sizes varying as in [C559](Yin_C_A0559_v1.md#statement).
   The omitted-zero logarithmic determinant is nonnegative on all integral matrices over any of these products, also with an arbitrary sofic extra factor in place of \(H\).

Use left convolution, regular trace summed on matrix diagonals and rank equal to the trace of the range projection.
The conditional rank assertion uses mixed products of the inputs.
It makes no general preservation claim for arbitrary nonsofic groups.

## Argument

### Making each generator a commutator

Put
\[
  W(K)=\left\langle K\times\langle u\rangle,\ v_1,\ldots,v_m
        \ \middle|\ v_i u v_i^{-1}=h_i u,\quad 1\le i\le m\right\rangle,
                         \qquad \langle u\rangle\cong\mathbb Z.        \tag{2}
\]
This is a multiple HNN extension identifying infinite cyclic subgroups, since the second coordinate of \(h_i u\) is \(u\).
Use [normal form and the tree action of C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
The vertex group embeds and every element of finite order is conjugate into it.
In particular \(K\) embeds and torsion-freeness passes to \(W(K)\).
With \([v,u]=v u v^{-1}u^{-1}\), we have \(h_i=[v_i,u]\).
Thus the \(m+1\) letters \(u,v_1,\ldots,v_m\) generate \(W(K)\).
A finite presentation for \(K\) gives one on these letters by substitution in the given relators of \(K\) and the relations of the direct product and (2).
The construction is functorial for marked epimorphisms, keeping \(u,v_i\) fixed.

A word of length \(N\) in these letters is tested by reducing consecutive vertex syllables, recording a word on the \(h_i\) and an exponent of \(u\) for each.
For a pinch at a vertex of exponent \(r\), membership in \(\langle u\rangle\) or \(\langle h_i u\rangle\) tests equality of the first component to \(1\) or \(h_i^r\) respectively.
Replace a pinch by the corresponding group element on the other side, keeping exponent \(r\).
The sum of absolute exponents never increases and is at most \(N\).
Each pinch adds at most \(N\) letters to the first components and removes two stable letters.
Concatenating vertex syllables adds no letters.
Even repeated scans for a pinch take polynomial time apart from polynomially many word tests on lengths at most \(N^2+N\).
A reduced expression with stable letters is nontrivial, and a final vertex syllable uses one exponent and one more word test.
This gives the required bounds with no dependence on the result of a subgroup membership decision beyond these word tests.

### A finite cyclic set of coordinates

Let \(d=2(m+1)\), \(L=2d^2+1\) and
\[
                p_j=Lj+j^2\quad(1\le j\le d),\qquad
                M=2p_d+1,\qquad I=\mathbb Z/M\mathbb Z .
\]
All nonzero ordered differences of these positions are distinct in \(I\).
Indeed signed differences have absolute value less than \(M/2\), so coincidence modulo \(M\) gives integer equality.
In \(p_j-p_k\), the absolute value of \(j^2-k^2\) is less than \(L/2\).
Consequently a nonzero difference determines \(j-k\), then \(j+k\), hence both indices.

Take \(W=W(K)\).
Let \(b\) generate an infinite cyclic group acting on \(W^I\) by the shift \((b x b^{-1})(t)=x(t-1)\), where the left hand side means evaluation at \(t\) after conjugation.
At the first \(m+1\) positions \(p_j\) place \(u,v_1,\ldots,v_m\) in order, and at the last \(m+1\) repeat that list.
With identity elsewhere, these entries specify \(a\in W^I\).
Define
\[
          L_0=\langle b^r a b^{-r}:r\in I\rangle\le W^I,\qquad
          J(K)=\langle a,b\rangle=L_0\rtimes\langle b\rangle.           \tag{3}
\]
Translations of the tuple are indexed by \(I\) even though \(b\) has infinite order.
The action restricts to \(L_0\), and the decomposition is exact by projection to the shift group.
In particular torsion-freeness passes to \(J(K)\).

Put \(a_j=b^{-p_j}a b^{p_j}\).
For \(1\le i\le m\), the two translates \(a_{i+1},a_1\) have just one common occupied position, namely zero, by uniqueness of the differences.
Their commutator
\[
                            [a_{i+1},a_1]                              \tag{4}
\]
is the copy of \(h_i\) at zero by (2).
This gives the embedding and the length estimate.
The same formulas apply to a quotient of the marked input.
In particular the map defined by \(W(K)\to W(Q)\) on all coordinates and the identity on the shift induces \(J(K)\to J(Q)\) as claimed.

For distinct \(s,t\in I\) and any one of the \(m+1\) generators of \(W\), there are two translates placing that generator at \(s\).
At most one of them can have \(t\) occupied, by the nonzero difference \(t-s\).
The other therefore supplies this generator in the first component and identity in the second.
Interchanging the components shows that the projection of \(L_0\) onto these two copies of \(W\) is onto.
This works for every pair of components.

By [Bridson, Howie, Miller and Short, Theorem 3.7, p. 15](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15), from the \(M\) finite presentations of \(W\) and the finite list of translated tuples, one obtains a finite presentation for \(L_0\) on that list.
The theorem asks that each pair projection generate a subgroup of finite index, which here has index one.
The tuple list is a set of distinct elements, since equality of two distinct translates would require at least two overlapping occupied positions and every displayed entry is nontrivial by normal form.
We apply the algorithm only on these inputs.
Adjoin \(b\) acting by the cyclic permutation of the translated tuples.
This presents (3) since that permutation already gives the indicated automorphism of the presented group and a word reduces by moving the shift to one end.
Eliminating the translates by their expressions in \(a,b\) gives the desired presentation on two letters.
The theorem is used at statement level.
On 14 December 2026 UTC I checked the [arXiv v1](https://arxiv.org/abs/1205.6175v1) formulation on pp. 2 and 15 and the input to the algorithm, without a new audit of the effective fibre product theorem used there.

To test a word on \(a,b\), move all shifts to the right, checking that the final integer displacement vanishes.
This leaves \(M\) words of length at most \(N\) in \(W\).
Apply the preceding normal form algorithm to each.
The construction of the words takes polynomial time in \(M+N\), independently of the size of the presentation obtained for \(L_0\).
The bounds of part 1 follow since \(M=O((1+m)^3)\).
This concerns computation after the input data have been prepared.
No polynomial time bound is needed for computing a finite presentation.

### Images of the embedded group

If \(K\) is sofic, then \(K\times\mathbb Z\) is sofic.
Adjoin the \(v_i\) successively.
Each application of [Collins and Dykema, Corollary 3.6](../audits/literature/CD11/Yin_U001.md#hnn-soficity) has infinite cyclic edge subgroup, so gives soficity.
A finite direct product and the extension by an infinite cyclic shift preserve soficity as in [C555](Yin_C_A0555_v1.md#two-generators-suffice).
Taking the subgroup (3) gives the forward implication.
For the converse use (4) and restriction to subgroups.

If \(K\) is residually finite, we verify the same property for \(W\).
Take any nonidentity normal form.
For each vertex between possibly cancelling stable letters record the nonidentity first-coordinate difference from the required element for membership at its exponent \(r\).
If there are no stable letters also record the final first coordinate if nontrivial.
Choose a finite image \(F\) of \(K\) preserving the nonidentity of all these elements.
Choose a positive integer \(l\) divisible by the orders of the images of every \(h_i\) and larger than the absolute value of the final exponent in a vertex-only word.
Replace the vertex by \(F\times(\mathbb Z/l\mathbb Z)\) keeping the conjugation relations (2).
The source and image cyclic groups now both have order \(l\).
The tested nonmembership conditions persist, because changing the exponent by \(l\) does not change the required first-coordinate element.
Thus the word stays nontrivial by normal form.
The resulting multiple HNN extension of a finite group has a finite image preserving this word, by the [finite path argument of C577](Yin_C_A0577_v1.md#the-permutation-model).
Explicitly take the finitely many vertex group orbits visited by the path from the identity.
Each partial action of a stable letter on this union matches full source orbits with full target orbits.
Pair the remaining orbits, which have the same size on each side, and extend the given partial bijection equivariantly.
The resulting finite permutation representation realizes the word along that path.
This proves residual finiteness of \(W\).
An element of \(W^I\rtimes\langle b\rangle\) with nonzero displacement survives in a finite cyclic quotient.
Otherwise take a common finite image of \(W\) detecting a nontrivial coordinate and let the cyclic group of order \(M\) shift these finite factors.
This proves the assertion for \(J(K)\), and restriction to \(K\) gives the converse.

For every sofic quotient \(Q\), the epimorphism to \(J(Q)\) restricts to the prescribed quotient on \(K\) followed by its embedding.
It also preserves torsion-freeness of the target when required.
This proves (1), since maps in the other direction of the comparison merely restrict to \(K\).
For a finite quotient \(Q\), the target \(J(Q)\) is residually finite and thus a further finite quotient can be chosen injective on the finite subgroup \(Q\), by taking finitely many separating maps.
This proves the corresponding finite assertion.

### Mixed products in the sofic case

Fix the additional subgroup of \(I+3M_d(\mathbb Z_3)\).
For a single matrix we may restrict that subgroup to the countable subgroup on all occurring labels.
It is torsion-free and sofic by [the congruence calculation of C557](Yin_C_A0557_v1.md#the-specified-acting-group) and finite reductions.
Adjoining any finite number of infinite cyclic factors to the extra group preserves the hypothesis, since \(j\mapsto I+3j E_{12}\) is an embedding of the integers and we may use diagonal blocks.
Thus products of the vertex groups \(K\times\langle u\rangle\) with this factor have integral complex ranks, as do products with the original \(K\)'s included.

Replace any vertex factor by (2), one stable letter at a time.
The [product argument for a cyclic HNN extension in C562](Yin_C_A0562_v1.md#adding-conjugators-in-the-sofic-case) applies at each step.
In detail all the other factors together give a sofic group \(L\) with the determinant bound on its powers.
For the current sofic group \(P\) in the changing factor, both inclusions of the cyclic edge group into \(P\), multiplied by \(L\), have equal filtrations by [C459 (2)](Yin_C_A0459_v1.md#statement).
Each edge product inherits integral ranks by inclusion in \(L\times P\), and its regular closure is rank closed.
The [graph formula of C417 (5)](Yin_C_A0417_v1.md#conclusions) therefore preserves integral ranks, since the vertex group at this step is \(L\times P\).
The stable letter acts trivially on \(L\), so the group obtained is exactly the required product.
Each such step preserves soficity as just proved.
The induction proves the assertion for arbitrary mixed products using \(W(K)\)'s and the inputs.

For each output now use \(M\) copies of the corresponding \(W(K)\).
Adjoin the shifts on those blocks one at a time.
The [rank formula of C509 (1)](Yin_C_A0509_v1.md#statement) expresses the rank of a complex matrix as a limit of successive differences of finite section ranks over the preceding group.
Thus integral ranks pass through each shift extension.
Restriction to the subgroups (3) finishes this case.

Finally, if \(H\) only has the stated finite table embeddings, it is sofic by approximating finite tables in the indicated matrix groups, which have separating finite quotients.
For any finite marking in \(H\), embedding successive balls realizes it as a limit of markings in those groups.
Keeping all the other factors fixed gives the corresponding marked limit of products on any finite list of labels.
These products have the common determinant bound by [Elek and Szabó, Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001) for sofic groups.
Apply [C476](Yin_C_A0476_v1.md#statement) to pass the complex ranks to the limit.
The determinant assertion for the extra sofic factor follows directly from soficity of the product.
This proves part 3.

## Current assessment

[Selected decision](#decision-reviewed-two-generator-presentation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:49 |
| status | open |
| reason | The two-generator embedding, effective presentation and word bounds, quotient tests and mixed rank assertion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All markings and algorithms, both quotient classes, actual embedding, torsion-freeness, ranks on mixed products and the determinant bound under the stated hypotheses. |
| argument | [Argument](#argument) | Whole proof including (1)–(4), the pair projections, presentation and complexity, the finite quotients and passage to the finite table condition. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN normal form, inclusion of vertex groups and tree action on torsion. |
| dependency | [BHMS13](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | ArXiv v1, Theorem 3.7 on producing a finite presentation on the given list under virtual surjectivity to pairs. |
| dependency | [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 for infinite cyclic edge groups. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Products and extension by the shift in the sofic case. |
| dependency | [C562](Yin_C_A0562_v1.md#adding-conjugators-in-the-sofic-case) | Product argument for successive cyclic HNN extensions. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Equality of the filtrations in the product with an amenable subgroup of a sofic group. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Rank closure on the edges and graph formula for the nullity groups. |
| dependency | [C557](Yin_C_A0557_v1.md#the-specified-acting-group) | Level-three congruence groups. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | The section rank formula for cyclic quotients. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Complex rank convergence on markings with the common determinant bound. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Nonnegative logarithmic determinant with zero omitted for sofic groups. |
| support | [C577](Yin_C_A0577_v1.md#the-permutation-model) | Finite images detecting paths in the extensions of finite groups. |
| support | [C579](Yin_C_A0579_v1.md#the-sparse-marking) | Isolating a commutator by unique differences. |
| support | [C580](Yin_C_A0580_v1.md#statement) | Definition of the sofic radical. |

### Decision reviewed-two-generator-presentation

| Field | Value |
| --- | --- |
| date | 2026-12-14T10:19 |
| status | proved |
| reason | The cyclic HNN extensions make the original tuple into commutators. The two occurrences of every letter allow surjection onto every pair of coordinates while retaining the unique overlaps. This gives the effective presentation and the asserted quotient and rank properties. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All markings and algorithms, both quotient classes, actual embedding, torsion-freeness, ranks on mixed products and the determinant bound under the stated hypotheses. |
| argument | [Argument](#argument) | Whole proof including (1)–(4), the pair projections, presentation and complexity, the finite quotients and passage to the finite table condition. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN normal form, inclusion of vertex groups and tree action on torsion. |
| dependency | [BHMS13](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | ArXiv v1, Theorem 3.7 on producing a finite presentation on the given list under virtual surjectivity to pairs. |
| dependency | [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 for infinite cyclic edge groups. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Products and extension by the shift in the sofic case. |
| dependency | [C562](Yin_C_A0562_v1.md#adding-conjugators-in-the-sofic-case) | Product argument for successive cyclic HNN extensions. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Equality of the filtrations in the product with an amenable subgroup of a sofic group. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Rank closure on the edges and graph formula for the nullity groups. |
| dependency | [C557](Yin_C_A0557_v1.md#the-specified-acting-group) | Level-three congruence groups. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | The section rank formula for cyclic quotients. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Complex rank convergence on markings with the common determinant bound. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Nonnegative logarithmic determinant with zero omitted for sofic groups. |
| support | [C577](Yin_C_A0577_v1.md#the-permutation-model) | Finite images detecting paths in the extensions of finite groups. |
| support | [C579](Yin_C_A0579_v1.md#the-sparse-marking) | Isolating a commutator by unique differences. |
| support | [C580](Yin_C_A0580_v1.md#statement) | Definition of the sofic radical. |
| review | [Independent finding R535](../audits/reviews/Yin_R_A0535_v1.md#finding) | Whole proof including the algorithm of BHMS13, normal forms, the bounds on words, finite images and mixed products. |
