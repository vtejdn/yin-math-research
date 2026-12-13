---
author: Yin
---

# Independent review of rank denominators for extensions of groups virtually acting on a tree

## Virtual tree quotients

At 2026-12-13T04:04 UTC I completed the independent review for Yin of the [working-tree candidate of 2026-12-13T03:58](../../claims/Yin_C_A0433_v1.md#decision-virtual-tree-quotients).
I received the fixed candidate, review scope and human research objective and had no part in development or repair.
I read no drafts, development discussion or author defenses.
I reconstructed the proof and reported my first finding before reading earlier project reviews.
I then compared the unchanged inputs with the particular independent findings cited below and checked their applicability here.

The [argument](../../claims/Yin_C_A0433_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0433_v1.md#statement).
I found no unresolved mathematical dependency.
The conclusion compares the two additive groups of dimensions even when the quotient has torsion.
Integrality for torsion-free extensions in the stated class follows when the quotient has denominator one.

### Groups and actual ranks

The core has finite index by the permutation action on the original cosets.
Intersecting with the kernel of the finite action on \(A\) still gives a normal subgroup \(K\) of finite index, and \(A\) is central in \(N\).
Restriction preserves absence of inversions.
I used [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) with [its tree inspection](Yin_R_A0341_v2.md#whole-finding), including Diekert and Weiß, arXiv v3, pp. 25–31, Theorem 3.19 and Corollary 3.20.
These cover both directions of the graph presentation, infinite quotient graphs and actions with kernel.
Subgroups of free groups act freely on the corresponding Cayley trees, so all vertex and edge groups in \(K\) are free.
Their conjugates in \(Q\) lie in \(K\) by normality.
Lifting a free basis gives a section over each such \(H\), and centrality identifies its full preimage with \(A\times H\).
The latter is locally indicable by projecting a finitely generated subgroup onto its free image or using its inclusion in \(A\) for trivial image.
The finite orbit hull of any finite cyclic subgroup has a fixed vertex in the absence of inversions, giving torsion-freeness of \(K,N\).

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) with [its independent finding](Yin_R_A0341_v4.md#regular-graph-filtrations).
The locally indicable vertices have denominator one and agreement with every subgroup, so part 1 gives denominator one for both graphs and the edge support condition for the actual regular closures.
This uses [the locally indicable case](../literature/JZLA20/Yin_U001.md#atiyah-proof) and [the actual division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) as checked in [R341 v2](Yin_R_A0341_v2.md#source-verification-and-limits).
The field is \(\mathbb C\), and passing between row and column kernels by adjoints preserves the unnormalized projection trace and covers all rectangular sizes.
The actual division rings here are regular and thus coincide with the regular closures.
[Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), checked with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), preserves supports and units by right coset decomposition and gives the needed inclusions of division closures.

For [C398](../../claims/Yin_C_A0398_v1.md#conclusions) I used [its independent finding](Yin_R_A0340_v1.md#whole-finding).
The evaluated ring contains the group algebra and lies in the actual regular closure, so the support condition just obtained concerns precisely the closure in (H) there.
The division ring \(D_A\) is the ordinary fraction field of \(\mathbb CA\) since the group algebra is commutative and every nonzero element becomes a unit.
The universal property starts with the scalar denominators, including for the trivial group.
The identity loop presentations over \(A\) and over the trivial group have agreement at every incidence.
The last application of C398 first yields the vertex localizations for \(A\times H,H\), then those for \(N,K\), including the intermediate localization at the original vertex matrices.
Elimination over a division subring gives the same invertibility test in the affiliated ring.
These applications allow trivial vertex groups, no edges and infinite bases.

For either normal finite-index pair \((J,L)\), C399 v4 gives (2), \(d(J)\mid m\), equality of closures and semisimplicity.
Taking adjoints carries the image of an idempotent on left rows to the image of the adjoint idempotent on right columns, preserving dimension over \(D_L\).
The coset matrix represents this restricted map on columns with \(m\) coordinates per original coordinate.
Its division ring rank equals the actual support trace, which is \(m\) times the original support trace.
By [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) the range projection belongs to the regular matrix ring.
Conversely all projections occur as idempotents.
Thus the dimension image in (3) is \(m\Lambda(J)\) by the dimension group calculation of C399 v4.
This avoids taking a trace of an unbounded idempotent and works for several simple blocks.

### Simultaneous localization and projective classes

I checked [the proof of C407](../../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) and [its independent review](Yin_R_A0349_v1.md#simultaneous-localization) at the ring steps used here.
The hypothesis on a product action in C407 need not hold for \(N\).
Instead C398 supplies the embedded \(S_0\), equality of actual and inner ranks and generation of \(K_0(S_0)\) by the unit, which maps to one over \(D_N\).
The graph resolution splits on either tensoring side because the final quotient is free.
After tensoring, all induced summands are free on the remaining side since the incident rings are division rings.
This proves heredity on both sides.
Conjugation transports the vertex localizations, so all inverse entries needed to generate \(S\) come from \(\Delta\), and \(G\) preserves the set and ring.

For a zero fraction \(aP^{-1}b\) the border has rank equal to the size of \(P\) by elimination over \(D_N\).
Its inner rank factorization gives \(P=XZ,\ b=XW,\ a=YZ,\ YW=0\).
When \(P\) is invertible in \(S\), stable finiteness inside \(D_N\) makes \(X,Z\) invertible in \(S\), so the localization at all such matrices already gives \(ZP^{-1}X=I\).
The fraction there is zero, proving injectivity, and generation gives surjectivity.
For a map into a division ring inverting \(\Delta\), first extend to \(S_0\).
Differences of expressions for the same element have triangular pivots built from those denominators and identities, so the same factorization makes their evaluations zero.
This gives the separate extension assertion.

The hereditary localization argument of C407 applies to \(S_0\to S\) and then \(B\to D_G\).
It uses [Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) for multiplication and first self-Tor, with heredity of the source and injectivity for the projective class lift.
For the first map the composite to \(K_0(D_N)\) sends the generator to one, hence the surjection onto \(K_0(S)\) gives the isomorphism in (4).
For \(B\), conjugating an \(S\)-linear splitting by representatives and averaging works because cocycle units of \(S\) act trivially by conjugation on such splittings and \(m\) is invertible.
Freeness over \(S\) then gives heredity.
Any map inverting the specified matrices over \(\mathbb CN\) extends there to \(D_N\).
It agrees on \(S\) by generation and intertwines the representative actions by uniqueness.
The factors already lie in \(N\), so (2) gives the universal property of the injective second map.
Only a surjection on classes is required, allowing differences of induced projectives.

### Formal parameter and the tree representation

For countable \(A\), the map into its rationalization is injective by torsion-freeness.
A rational basis there has at most countable size, whereas \(\mathbb C\) has uncountable rational dimension.
In (5) the identity coordinate therefore separates \(A\), and left translation sends the coefficient at \(f\) to the coordinate \(gf\), giving exactly the required equivariance even for nonfaithful actions.

The largest term gives the domain property for central polynomials over each division ring.
Left multiplication by either of two nonzero polynomials of degree at most \(c\) embeds the right vector space of polynomials of degree at most \(h\) into the one of degree at most \(h+c\).
Twice the source dimension exceeds the target dimension eventually, giving a common nonzero right multiple.
Right multiplication works on the other side.
This adapts [the Ore calculation](../literature/Lin06/Yin_U001.md#amenable-domain-localization) directly to the polynomial monoid.
Inclusions of division rings extend to these fractions since nonzero polynomials remain nonzero.
For the localization of \(YJ\), the extension on \(\mathbb CJ\) commutes with the image of \(Y\) because the corresponding scalar matrices commute with every inverted matrix and hence with its inverse.
In a representation \(P=aM^{-1}b\) for a nonzero polynomial, powers of the central variables can be put in the outer row after taking a block sum of presentations over \(\mathbb CJ\).
The border has Schur complement \(-P\), so any map inverting the designated matrices inverts \(P\).
This gives the required universal property for both \(K\) and each free subgroup used in the proof.

In \(T/zT\) the relations set each \(a\in A\) equal to the identity, giving the group algebra \(Y[N/A]=YK\).
Every matrix in the localization set over \(YK\) lifts, and reducing the inverse relations thus gives \(U/zU=E\) by [the universal property](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures).
The parameter commutes with all inverse entries.
Conjugation on \(K\) preserves the actual division ring by [LL18, Lemma 2.7](../literature/LL18/Yin_U001.md#normal-crossed-product).
Together with permutation of variables this preserves the tests over \(E\).
Consequently the action extends to \(U\), still inner on \(N\) by uniqueness.

I checked (6) using one orientation per geometric edge as in C398.
The \(N\)-action factors through the surjection onto \(K\), so the orbit graph and lifted tree can be the same.
A translator lifts to a translator because its action factors through \(K\).
Both maps from the edge group to \(N\) in the comparison project to the same map to \(K\).
Their pointwise quotient belongs to the central \(A\), so it is a homomorphism, with the displayed sign in the edge relation.
Every edge preimage is generated by \(A\) and the chosen lifts from one incident splitting, exhausting the relations even for coincident incidences.

The exponential twist of the first incident group fixes \(Y\) and reduces to the inclusion.
Matrices with invertible constant term admit two-sided formal inverses by recursive multiplication.
Thus the free subgroup localization gives \(\theta_e\), reducing to the identity by uniqueness.
Each vector has finite support in the chosen left basis over \(D_{C_1}(x)\), so applying the twist to its coefficients defines \(Y\)-linear endomorphisms at every order, even for an infinite basis.
Multiplying on the left by \(c_1\) multiplies the twisted coefficients by \(E_{a_e(c)}c_1\).
Hence \(W_e L_{c_2}W_e^{-1}=E_{a_e(c)}L_{c_1}\).
On tree edges the constant term of \(W_e\) is the identity.
Unique finite paths give all \(Z_v\), and conjugating the vertex maps by them leaves the common central scalars unchanged.
The assigned letters then satisfy the edge relations, with identity on the tree and no extra condition on a loop.

At constant order the resulting representation acts by left multiplication, so the defining matrices act invertibly on columns and (6) extends to \(U\).
Its reduction on \(E\) is faithful since left multiplication is detected at the unit.
Thus \(z^ju\in z^{j+1}U\) forces \(u\bmod z=0\) by the coefficient of order \(j\).
Surjectivity onto the successive quotient is by definition.
No equivariance of the chosen bases or of (6) is needed.

### Completion, vertex inverses and reduction

The successive quotient isomorphisms determine each coefficient of a compatible truncation after subtracting the preceding lifted terms.
Conversely every such sequence of coefficients defines compatible truncations.
Multiplication by \(z\) shifts this expansion, proving injectivity on \(O\) and identifying the kernel of reduction with \(zO\).
A lift of the inverse residue gives both inverse identities modulo \(z\), and geometric series correct each identity in the complete ring.
Factoring the first nonzero power of the central parameter now makes every nonzero element invertible in \(L\).
This reasoning needs no separatedness of \(U\).

For every conjugate vertex subgroup as well, the chosen section reduces to the subgroup inclusion, so the required matrices over \(YH\) lift to units over \(O\) by the same inverse argument.
The extension on \(D_H(x)\) reduces injectively.
Thus the coefficients of the exponential sum in the proof belong to a single lifted division ring and a first nonzero coefficient would remain nonzero in the residue.
For \(r\) distinct group elements the resulting first \(r\) equations have central Vandermonde determinant with all factors nonzero by (5).
Characteristic zero allows the factorials to be cleared.
This proves injectivity on \(D_H[A]\).

In \(\widetilde H=A\times s(H)\) the subgroup \(s(H)\) is normal, so [LL18, Lemma 2.8](../literature/LL18/Yin_U001.md#normal-crossed-product) gives independent \(A\)-components over its actual division ring, with the direct sum interpreted as in the source unit's correction.
The ring is a domain inside \(D_{\widetilde H}\), and \(A\) is abelian and amenable.
[Lin06, Theorem 2.6](../literature/Lin06/Yin_U001.md#amenable-domain-localization) therefore gives its division ring of fractions, equal to \(D_{\widetilde H}\) there by minimality.
In \(L\) all these nonzero denominators are invertible, so the original map on \(\mathbb CN\) inverts every matrix in \(\Delta\).
Uniqueness of extension to \(S\) gives equivariance, independently of the choices of vertex sections.

The action on \(O,L\) fixes \(z\) and its defect for the representatives is inner by the corresponding image of \(c(f,g)\), a unit already in \(O\).
This gives both crossed products and the map \(B\to B_L\).
Reducing \(B_O\) gives (7) with precisely the original \(D_Q\) on constant coefficients by (2) and independence of the summands.
The variables commute with \(D_K\) and can be permuted by \(v_f\).
There is no step reducing the inverses in \(S\) modulo \(z\).

For each finite projective \(P\), both multiplication maps in the proof identify the indicated bimodules on the same coset bases.
Restriction to \(S\) preserves finite projectivity and the two dimension functions agree on \([S]\), hence on all of \(K_0(S)\) by (4).
The \(B_O\)-span of an \(L\)-basis therefore spans a space of dimension \(r\) and is generated over \(O\) by the finitely many translates.
In left coordinates a common central power puts these rows in \(O^r\) without changing their module up to isomorphism.
A nonzero entry of least order divides all entries on both sides.
Left row operations and right column operations over \(O\) isolate it by invertible changes.
Induction leaves exactly \(r\) nonzero pivots by passage to \(L\).
The resulting rows are free over \(O\), and reduction thus has dimension \(r\) over \(E\).
Centrality of \(z\) makes the quotient a module over (7), also for \(r=0\).

### Divisibility and limits

I checked [the filtered count of C393](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) with [R334](Yin_R_A0334_v1.md#finding), including the componentwise convention for Dickson's lemma in Nagel and Römer, arXiv v2, Remark 3.1(i).
Here the degree filtration is on the free module mapping to \(W\).
Each \(W_n\) is stable under every \(v_f\) and \(D_K\), because the action preserves degree and the cocycle has degree zero.
Finite generation follows from finite \(D_K\)-dimension, and semisimplicity gives projectivity over \(D_Q\).
Thus (3) gives divisibility by \(m/d(Q)\) in every degree.

The leading exponent sets in the kernel are upward closed componentwise by left monomial multiplication.
The total degree order keeps each witnessing row in the required truncation.
Normalizing and cancelling leading terms on the left gives the dimension of that kernel truncation, and intersections of the finitely many translates use coordinatewise maxima.
Subtracting the eventual binomial count from the free count gives a polynomial for \(b(n)\).
The identity translates of the basis give the lower bound.
A common right denominator for all generator coordinates gives an injective left \(D_K\)-linear map to polynomial rows with a fixed degree shift.
Together these bounds give coefficient \(r/m!\) in degree \(m\), including the zero module.
Taking \(m\) forward differences preserves divisibility and gives \(r\) eventually.
Applying this to the reduced lattice proves (8) for the dimensions generating the image of \(K_0(D_G)\) by (4).
Hence \(m/d(Q)\mid m/d(G)\), which gives \(d(G)\mid d(Q)\) and precisely the asserted inclusion of additive groups.
This includes \(m=1\) and the trivial kernel.

For arbitrary \(A\), let \(G'\) be generated by the supports of the entries of a single finite matrix over \(\mathbb CG\).
Then \(A'=G'\cap A\) is countable.
The action of \(Q'\) on it is the restriction of the original action and still has finite image.
The subgroup \(K\cap Q'\) remains of finite index and its stabilizers are free.
Subgroup trace preservation gives the inclusion for every generator of \(\Lambda(G)\), with \(d(Q)\) finite independently of the size of \(A\).
No uniform choice of character across these subgroups is needed.
For \(A\cong\mathbb Z\) the automorphism group has order two.

If \(Q\) is torsion-free with denominator one, all torsion in \(G\) would lie in \(A\), and the actual division criterion gives the [domain assertion](../../tasks/Yin_T_A0002_v1.md#contract).
Each finitely generated subgroup inherits these hypotheses on torsion and ranks.
I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) with [the independent verification of its equivalence](Yin_R_A0172_v2.md#whole-finding) beyond its original self-review.
[The regular closure equalizer](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and generator balancing give the unrestricted equation after clearing the two outer denominators and negating the tuple.
Conversely the two \(L^2\) legs of each finite-rank tensor permit cancellation of the outer units after balancing.
In a division ring scalar kernel projections are zero or the unit, so this detects the division closure for the same affiliated input, with existential witnesses on every finite marking as in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

After subdivision a vertex pair stabilizer permutes finitely many original endpoint pairs with trivial kernel.
Torsion-freeness makes it trivial, and a first vertex stabilizer acts freely on the other tree.
For [C410](../../claims/Yin_C_A0410_v1.md#conclusions) I used [R352](Yin_R_A0352_v1.md#tree-exchange-family) for the torsion-free action and index-two permutation kernel.
The denominator divides two, and (1) leaves the value for this quotient undecided.
For [the earlier quotient class](../../claims/Yin_C_A0399_v3.md#conclusions) I checked [R341 v3](Yin_R_A0341_v3.md#whole-finding).
Its kernel hypothesis holds for \(A\) and it requires no action restriction there.
[C428](../../claims/Yin_C_A0428_v1.md#the-kernel-detected-by-unipotent-representations) provides motivation only.

I found the source coverage adequate at these scopes.
I used the cited edition-specific inspections and unchanged independent findings, without a new reading of the original papers or a full audit of their proofs.
I did not repeat the exploratory search or assess priority.
The proof gives neither a general embedding of \(D_N\) into \(L\) nor an answer to [A0001](../../tasks/Yin_T_A0001_v1.md#contract), A0002 or A0003 under torsion-freeness alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Virtual tree quotients](#virtual-tree-quotients) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Virtual tree quotients](#virtual-tree-quotients) | [Statement](../../claims/Yin_C_A0433_v1.md#statement) | All discrete extensions with the stated action and tree hypotheses, (1), arbitrary cardinalities, cyclic kernels, integrality, domain, deletion and both tree applications. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Argument](../../claims/Yin_C_A0433_v1.md#argument) | Whole proof through (1)–(8), the two localization steps, group action, incompatible vertex splittings, completion, lattice, filtered dimensions and comparisons. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Simultaneous localization](../../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) | Border factorization, extension into a division ring, hereditary localization, averaging and projective class lifting after verifying replacement inputs. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Tree presentation](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Stabilizers, tree letters, restrictions and free actions without faithfulness or finiteness of the quotient graph. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Graph and index results](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Incidence supports, denominator one, dimension groups, semisimplicity, coset matrices and (2)–(3). |
| [Virtual tree quotients](#virtual-tree-quotients) | [Graph localization](../../claims/Yin_C_A0398_v1.md#conclusions) | Embedding, inner ranks, projective classes, graph resolution and localization at vertex and group matrices. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Rank preservation, actual inclusions and reflection of units. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for complex coefficients and torsion-free groups. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Normal subgroup coefficients](../literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for automorphisms and independence with the split normal subgroup. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Fractions](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 for abelian group coefficients in a domain and the dimension argument adapted to central polynomials. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Matrix localization](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Universal property and distinction from the image in a specified ambient ring. |
| [Virtual tree quotients](#virtual-tree-quotients) | [First Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the two square matrix localizations used in (4). |
| [Virtual tree quotients](#virtual-tree-quotients) | [Polynomial coefficients](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Leading exponents and the eventual polynomial count as adapted to a free module kernel. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Every affiliated input on each finite marking under the division property. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Arithmetic examples](../../claims/Yin_C_A0410_v1.md#conclusions) | Torsion-free action, componentwise subgroup of index two and denominator bound. |
| [Virtual tree quotients](#virtual-tree-quotients) | [Prior extensions](../../claims/Yin_C_A0399_v3.md#conclusions) | Comparison only for the earlier quotient class with torsion-free abelian kernel. |
