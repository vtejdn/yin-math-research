---
author: Yin
---

# Independent review of the finite edge tests and invisible edge embeddings

## Finding

At 2026-12-30T18:17 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of [C2587 v1](../../claims/Yin_C_A2587_v1.md#statement).
The reviewer received the fixed mathematics, the specified dependency and source passages, the original contract and the indicated example data, without prior findings, development discussion or author defenses.
The proof establishes both assertions, including the two incidence conditions in place of retractions and the simultaneous choices for a finite graph.
I found no mathematical gap or missing source for the substantive inputs used here.

### Vertex maps and common edge kernels

Deleting one site gives the stated semidirect product because conjugating its group by two representatives of the same left coset gives the same map, and the conjugates with the remaining group generate both presentations.
For distinct cosets \(xL,yL\), the joint finite test on \(x^{-1}y\) and its retraction keeps their images distinct modulo the image of \(L\).
Taking products of these tests preserves each reduced free product word under consideration.
The [deletion argument](../../claims/Yin_C_A0741_v1.md#the-kernel-and-the-stable-finiteness-tests) only needs the [free product and finite index assertions](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) here.
In particular, after replacing the coset space and acting group by finite ones, the free product of the copies of the deleted site group has finite index in the new semidirect product.
Finite induced subgraphs suffice by retraction.
For any retract, the same diagonal test separates outsiders, and the retraction followed by the inverse incidence and prescribed homomorphism gives the extension.
Retractions onto nested subgroups compose.

In (2), \(M\) fixes \(S\) pointwise, preserves its complement and transports labels unchanged.
Thus \(r_S(m^{-1}v)=r_S(v)\) for \(m\in M\).
Each nonempty transporter from \(s\) to \(t\) is a left coset of \(J_s\) and contributes at most \([J_s:M]\) positions, finite by taking a finite intersection of finite index subgroups of \(J_s\).
The identity \(f_{jv}(gM)=f_v(j^{-1}gM)\) gives the required action convention.
Amenability passes to \(M\) by the right coset decomposition of a left Følner test and to its conjugates by transport.
The [first case of C2585](../../claims/Yin_C_A2585_v1.md#statement) applies with a point as auxiliary space and the complete graph on \(J/M\), whose graph product of copies of the finite group \(P_0\) is the restricted direct product.
The image inherits \(\mathsf B\) as a subgroup by [C2535](../../claims/Yin_C_A2535_v1.md#the-enumerable-tests).
The empty list of requirements permits the trivial target and any one site.

For (3) fix all the initial targets across the finite graph before adding any maps.
For a target \(P\), at most \(|P|^k\) restrictions occur if \(k\) pinch elements generate \(A'_e\), including \(k=0\).
Only restrictions from the whole \(A_e\) enter this intersection of kernels.
The second incidence condition applied to those generators realizes each such restriction at \(M\), so the kernel at each end on \(A'_e\) is contained in \(D_e\).
In reverse, every coordinate component, even one appended for a different incidence, is a homomorphism on the entire \(A_e\) into an original target before restriction.
Thus it kills \(D_e\).
This proves equality at both ends, including two distinct incidences at a loop vertex.
Precomposing by \(\alpha\in\operatorname{Aut}(A_e)\) leaves the subgroup unchanged and uses \(\beta\alpha^{-1}\) on the transported finite set to realize a prescribed \(\beta\).
Neither equivariance nor invariance of \(A'_e\) under \(\alpha\) is needed.

### Passage to the determinant and torsion

For a finite table choose the same representative loop at every occurrence of an element, using the empty loop for the identity.
The reductions of product relations and pairwise differences involve a finite connected subgraph and finitely many pinch elements.
All these pinches survive, while a forbidden pinch stays forbidden by projection to \(J\) or the initial separating coordinate at \(M\).
In that coordinate the entire image of \(A'_e\) is tested correctly because the supports of its chosen generators were included.
The same tests retain nonidentity labels of length zero.
The [reduced loop criterion](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) therefore gives an injective realization of this table in the new fundamental group.
The edge maps there are injective on the finite quotients just proved common, so [C2536](../../claims/Yin_C_A2536_v1.md#statement) gives \(\mathsf B\) there.
This argument requires no homomorphism on all the original edge groups into their replacements.

In the [finite Bernoulli tests](../../claims/Yin_C_A2535_v1.md#the-enumerable-tests), include inverses, intermediate products, translation endpoints and all label addresses of a putative negative polynomial trace.
The table realization preserves returns and the equality partition of those addresses, hence the joint bit law, the coefficient bounds and the trace itself.
This contradicts the sign in the realizing group.
The [constant coefficients](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) give left regular convolution with the summed matrix trace and zero omitted, including for singular and rectangular matrices.
The bound zero therefore covers both [A0006 v2 questions](../../tasks/Yin_T_A0006_v2.md#contract) on the stated classes only.

In the [tree action](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) each vertex stabilizer is conjugate to the corresponding vertex group.
There are no inversions, so even a central edge of the finite orbit hull gives a fixed vertex for a finite cyclic subgroup.
Projection in each semidirect product reduces torsion to the kernel if the acting group is torsion-free.
Finite support, deletion and cyclic reduction in the resulting free products then exclude torsion under the stated site hypothesis.

### Prescribed edges and source scope

I used the nonhalting group from the [simultaneous selection in C2535](../../claims/Yin_C_A2535_v1.md#conclusions), including \(\mathsf B(J)\) and the infinite order of \(w\).
The image of \(J\) under a map into a sofic group is a sofic quotient, so \(w\) dies.
The first two adjacent copies of \(U\) then have identical maps and commute, forcing their common image to be abelian.
All \(m\) copies have that same map.
In (4) the last coordinates are powers of fixed elements in separate commuting factors, and the first projection splits the embedding.
In the common abelian image the free part cancels coordinate by coordinate and the remaining torsion part is multiplied by its annihilator \(d\).
This includes \(s=0\), trivial abelianization and the trivial edge.
One finite \(m\) works for the whole finite product of the prescribed groups.
Restriction to each vertex gives the vanishing for the full group, and vertex inclusion preserves the nonsofic subgroup \(J\).

The finite product preserves residual finiteness, finite generation and, when stipulated, torsion-freeness and finite presentability.
For the latter one adds finitely many cross commutations to the factor presentations.
The regular action has trivial stabilizers, and the \(m-1\) indicated translates generate all the required site commutations by conjugation.
Each edge identification uses only a finite generating set even after twisting.
For \(F_r\), the generator inversion automorphism induces negation on abelianization, giving the two-site example.
The free group is residually finite by C740 and nonamenable for \(r\ge2\) by the positive boundary ratio of finite subsets of its \(2r\)-regular tree.

I compared the settings of Yin_D_A0115 (10), (11) and the finite edge examples, using the selected \(J\) above throughout.
In the cyclic lamp example the two lamps have identical images because \(w\) dies.
In the prescribed finite \(p\)-group example the constant lamps in \(D\wr C_m\) have zero abelianized image since conjugation identifies all \(m\) lamp maps there and \(m\) is the exponent of \(D\).
The finite edge requires no retraction by C2536, with the vertex covered by C2585.
The general assertion for arbitrary finite groups follows independently from (4).

I checked [Berlai and Ferov, arXiv v2, Theorem A](../../literature/pdf/BF16--arxiv-v2.pdf#page=2), [Fact 2.2](../../literature/pdf/BF16--arxiv-v2.pdf#page=4) and [Lemma 3.2](../../literature/pdf/BF16--arxiv-v2.pdf#page=5) for comparison with the local residual finiteness and diagonal arguments.
I accept [Diekert and Weiß, arXiv v3, Proposition 3.7 and Corollary 3.9](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), [Remark 3.13(ii)](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) and [Section 3.3](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) for the path and tree presentations, vertex inclusions, reduced edge sequences and coset action used here.
These checks cover the statements, conventions and applications of the cited inputs.
They do not constitute fresh full proof audits of the sources or the supporting Claims, verification of search history, or a completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2587_v1.md#statement) | All quantifiers, both incidence hypotheses, twists, determinant bounds, prescribed edge groups and simultaneous finiteness and torsion assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2587_v1.md#argument) | Whole proof including (2)–(4), normal forms, finite Bernoulli tests, examples and applicability of the direct dependencies. |
