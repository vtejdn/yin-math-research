---
author: Yin
---

# Independent review of the exchange equation over the linear span of two factors

## Two factors

At 2026-12-13T05:18 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-13T05:14](../../claims/Yin_C_A0436_v1.md#decision-two-factors).
I received the fixed candidate, the review scope and the human research objective.
I took no part in development or repair and saw no drafts, development discussions, proposer defenses or previous verdict on this candidate.
I reconstructed the argument and reported my initial finding before reading earlier project reviews of its inputs.
I checked the final clarification \(P_0\subseteq D_H^r\) in (12), which makes explicit the non-strict inclusion used in this review.

The [argument](../../claims/Yin_C_A0436_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0436_v1.md#statement).
I found no unresolved mathematical dependency.
In particular (11) is an equivalence even without (10) or finite generation of the quotient in (13).
Neither sufficient condition for parity has been established for all solutions.
The [unrestricted Atiyah question](../../tasks/Yin_T_A0001_v1.md#contract) remains open here.

### The two directions and multiplication

I checked the hypotheses against [C407](../../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) and [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations), using the unchanged arguments covered by [R349](Yin_R_A0349_v1.md#simultaneous-localization) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
The groups are torsion-free and \(K\) acts componentwise with trivial pair stabilizers.
At new vertices the joint endpoint permutations have trivial kernel, so torsion-freeness preserves this property on subdivision.
Consequently stabilizers in one direction act freely without inversions on the other tree.
The augmented tree sequence tensored over \(\mathbb C\) with any module gives a free resolution of length at most one for these stabilizers and their subgroups, on either side.
For \(K\) the induced vertex and edge terms have projective dimension at most one, giving the bound two.
This reasoning permits infinitely many orbits.
Local finiteness of both trees gives finite-index intersections within each direction, including the edge stabilizers.
The ring and module arguments using only \(K\) retain these hypotheses and need no exchanging element.

Restriction gives denominator one for all subgroups of \(K\) and their actual closures are division rings.
For (2) expand each stabilizer ring over its finite-index intersection with the chosen stabilizer, using adjoints to put the coefficients on the required side.
The expansion for every conjugate makes the indicated span a ring.
In a relation with finitely many distinct cosets the [common bounded multiplier](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) leaves the subgroup coefficients separated in the orthogonal coset spaces.
It is a unit in the affiliated algebra, so their vanishing gives injectivity.
This uses the calculation of [C36](../../claims/Yin_C_A0036_v1.md#restriction-to-a-subgroup-and-the-actual-crossed-product) independently of the prime-index conclusions there.

In (3) the absence of nonidentity elements in \(V\cap gHg^{-1}\) makes \(VgH\) a copy of \(V\times H\).
Clearing on the left in \(V\) and on the right in \(H\) uses two injective linear maps on the finite coefficient spans.
For bounded coefficients, approximate the right one in the \(L^2\)-norm of the group trace at fixed finitely supported left coefficient, then the left one at fixed bounded right coefficient.
Bounded left and right multiplication on the trace Hilbert space justify these two passages.
Thus each summand maps by the Hilbert space tensor identification of [C370 v3](../../claims/Yin_C_A0370_v3.md#a-trivial-intersection-gives-an-actual-hilbert-tensor-product), and distinct double cosets have orthogonal ranges.
The algebraic tensor embeds, and intersecting the two coefficient subspaces in each component gives precisely the group-ring component by extending bases.
This proves both multiplication assertions of length two and \(A\cap B=R\).

The graph ring argument in C407 gives heredity of \(A,B\), their \(K_0\) generated freely by the unit, and the indicated matrix localizations from \(R\), to \(D\) and from the vertex group rings to their division rings.
Here \(B\) is the second direction only.
[Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) gives multiplication and first self-Tor for each localization.
For the higher groups use heredity of the source or (2) and restriction of free resolutions.
The same second-stage assertion holds for the formal localization by [C424](../../claims/Yin_C_A0424_v1.md#application-to-the-crossed-product) with [R366](Yin_R_A0366_v1.md#formal-vertex-localization).
The equivariant map to the actual ring sends a formal solution to an actual one without any injectivity requirement.

### Finite presentation inside induced modules

For (4), a map between modules satisfying both vanishings has image with zero tensor as a quotient and zero first Tor as a submodule by heredity.
The two short exact sequences then give both vanishings for the kernel and cokernel.
Direct sums preserve these vanishings.
For finitely presented modules the kernel calculation uses a lift between finite projective presentations.
The kernel of the difference from the target relation map splits off the finite projective domain because the image is projective.
Quotienting by the source relations gives the required finite presentation.
For the separate finiteness observation the split embedding of the projective preimage \(L_2\) has all coordinates outside the finite support of \(L_1\) factoring through \(N\).
These maps vanish by adjunction into the division ring and injectivity of the coefficient ring.
Restricting the retraction to the finite coordinates proves the assertion even for an initially arbitrary submodule.

I checked [Schofield, arXiv:0708.0257v1, p. 2](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [Theorem 2.4, p. 4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4).
Both hereditary conditions hold and the finitely presented objects in (4) form a full exact abelian subcategory closed under extensions.
A nonzero finite projective survives extension to the division ring by its split inclusion in a finite free module.
Thus every nonzero object has homological dimension one.
The theorem gives finite length in this category on the right, and on the left by passage to the opposite ring.
There is no assertion of finite length for the underlying group-ring modules.

For finite index, expansion of \(D_J\) on the appropriate side computes restriction of both vanishing tests, and extension between the division rings preserves them under induction.
Finite presentations restrict by finite freeness and descend by adjoining the finite coset action relations.
For a normal subgroup the sum of the translates of a simple subobject of the restriction is finite and stable.
It belongs to the original category by descent and reflection of (4), so simplicity gives the entire object.
Each successive simple summand either lies in the preceding sum or has zero intersection with it.
Averaging a restricted splitting over the cosets gives a splitting before restriction.
Passing to the normal core proves the general restriction assertion and, by the finite sum of conjugate restrictions there, the induction assertion.

For simple \(N\), each double-coset term of the restriction of \(I\) to a vertex or edge stabilizer \(J\) uses only these finite-index operations and conjugation.
The kernel on \(Q\) of projection away from a finite subsum satisfies (4) and is finitely presented by the observation above.
Thus it splits inside that finite semisimple subsum.
These kernels exhaust \(Q\).
A simple object intersecting a sum nontrivially meets a finite subsum nontrivially, and the intersection there belongs to the finite category by the kernel calculation.
It follows that a maximal independent family spans and can be extended in \(I|_J\), giving the asserted splitting even at infinite index in \(K\).

In the pullback over \(I/Q\), lifting on vertex stabilizers splits the projection onto \(E_0\).
The section supported at the vertex fixed by \(H\) lifts the map from the inducing module of \(I\), splitting the projection onto \(I\).
Thus \(Q\) splits off \(I\oplus E_1\).
The latter is a sum of finitely presented induced modules free on restriction to \(V\) by the trivial opposite intersections.
The finitely many elements generating after extension to \(B\) use only finitely many summands.
Every other coordinate map vanishes because its target embeds under that extension, so the splitting restricts to a finite sum.
For a composition series, \(Q/Q_i\) embeds in the \(V\)-free quotient \(I/I_i\), giving zero first Tor with \(B\).
Hence \(B\otimes_R Q_i\) embeds in the finitely presented \(B\otimes_R Q\) and has zero tensor with \(D\) through \(A\).
The finiteness observation over \(B\) and right exactness supply precisely the hypotheses for each simple layer.
Extensions finish the induction, including the zero object.

### The one-direction obstruction and the trace

In (1) a one-sided inverse over \(D\) is two-sided, and \(Y^{-1}=h^{-1}\alpha(Y)\) lies over \(B\).
The action on rows squares to left multiplication by \(h\) and exchanges \(A^n\) and \(B^nY\).
Their intersection contains both sets of generators in (5).
The quotient by the intersection on either side embeds in a vector space over the vertex division ring of the other tree.
First Tor vanishes there by the vertex self-Tor calculation, and on submodules by heredity.
This gives the required injections before using (3), proving (5).

The rows of \(F^{-1}b\) give the indicated quotient of a finite sum of finitely presented cokernels in (4).
The ambient quotient \(D_H^n/(\mathbb CH)^n\) has zero first Tor because extension of the inclusion is an isomorphism by multiplication and first self-Tor vanishes.
The kernel of the presentation onto \(N\) thus satisfies (4) and is finitely presented by the finiteness observation.
The induced quotient \(A^n/L\) is \(V\)-free, so (5) and the inclusion of the rows of \(Y\) force \(M\subseteq L\).
For \(M/R^n\) extension to \(A\) gives (4) and extension to \(B\) gives a finite presentation.
The induced-module argument makes \(M\) finitely presented.
Restriction inside \(B^nY\) gives projectives at the first tree stabilizers, so this time the tree resolution has projective dimension bound one.
A finite free cover over \(\mathbb CG\) has finitely generated projective kernel over \(R\), and averaging the two conjugate splittings gives projectivity over \(\mathbb CG\).

For every finite projective term, [Ope26g](../literature/Ope26g/Yin_U001.md#ope26g-u001) applies to the algebraic group-ring idempotent.
I used [R308's independent support finding](Yin_R_A0308_v1.md#support-theorem) and checked the consequence separately.
Only the identity conjugacy class can contribute for torsion-free \(G\), so the unnormalized trace equals the rank after augmentation.
The [earlier consequence check](Yin_R_A0308_v1.md#torsion-free-consequences) is self-reviewed.
The involution interchanges the two module conventions and preserves this real trace.
Restriction multiplies it by two by the coset calculation, and elimination over \(D\) identifies the resulting dimension with that trace.
The resolution stays exact in positive degrees after extension to \(A\), and then resolves a free module, so its Euler characteristic is \(n\) and is even.
For \(X=PQ\) both square factors are units over \(D\), giving \(\alpha(P)\alpha(Q)P=hQ^{-1}\) and hence (1) for \(\alpha(Q)P\).
Twisted conjugation preserves the equation by \(\alpha^2=\operatorname{Ad}_h\), and even stabilization preserves parity.

### The two extensions and the sufficient tests

In (6) only finitely many inverse systems occur.
The transformed systems start at the rows of \(X\), already generated from the standard rows after extension.
Their matrices stay invertible over \(D\), and multiplication detects independence of the standard rows.
The surjection through \(A\otimes_R W\) therefore gives \(D\otimes_A L=D^n\).
First Tor for \(L\subseteq D^n\) vanishes by heredity of \(A\) and first self-Tor of \(D\).
The projective relation module has finite dimension after extension, so its split embedding has finite coordinate support already over \(A\).
The argument over \(B\) gives the same conclusions for \(N\).

For (8) use \(AB\) as a right \(B\)-module.
The inclusion into \(D\) becomes an isomorphism after tensoring with \(D\), since both products identify with \(D\) by multiplication.
The exact sequence gives \(\operatorname{Tor}_1^B(D/AB,D)=0\), then heredity gives \(\operatorname{Tor}_1^B(D/AB,N)=0\).
This proves (8) in the required order.
The inclusion \(N/M\subseteq D^n/L\) kills first Tor with \(A\) by restriction to \(H\).
Thus multiplication embeds \(A\otimes_R M\) into \(L\), and its image contains \(AW\).
The other direction follows with \(A,B\) exchanged.
The two successive extensions of the resolution in (7) are exact in positive degrees by the respective vanishing arguments for \(M\) and \(L\).

For (9) equality of projective classes gives stable freeness by adding a common projective and a complement.
The finite generating rows from \(Z\) yield \(CU=I_a\).
The block inverse construction over \(R\) gives \(C=EF^{-1}J\), so elimination in the displayed matrix gives \(-I_a\).
Its rows belong to the stabilized module and become a basis after extension, justifying the inclusion of \(R^b\) after a change of coordinates.
The finite set generating after extension to \(B\) then forces containment in \(L'\) by the same \(V\)-free quotient argument.
The exact sequence for \(R^b\subseteq Z\) gives both vanishings on the quotient and a finite presentation after extension to \(B\).
The induced-module result and passage to a direct summand prove (9).
For finitely generated \(M\) the two extensions of its relation module are finite projectives by (7) and finite presentation of \(L,N\).
The inclusion into a finite free module ensures injectivity of the unit and the required first Tor vanishing.
After (9) one further finite free cover suffices by the dimension bound two and averaging.

For the intermediate construction, comparison of the two sequences with kernel \(K_A\) identifies \(A\otimes_R P\) with \(A^m\).
The quotients by \(R^m\) of \(P,F\) and the ambient \(A^m\) satisfy (4) over \(H\), so their intersection also satisfies it.
The embedding of \(A^m/P_0\) into the sum of the two quotients gives zero first Tor with \(B\), including on \(F/P_0\).
This supplies the injection needed for the finiteness observation over \(B\).
The induced-module result then gives finite presentation of \(P_0\).
Its intersection with \(K_A\) contains the chosen generators, so after extension its image is the entire kernel.
Right exactness gives \(A\otimes_R M_H=L\), and \(W\subseteq M_H\) gives surjectivity onto \(N\) after extension to \(B\).
The stated quotient vanishings and the exchanged version follow.

Under (10), multiplication and (6) identify \(D\otimes_R I\) with \(D^n\).
The map into the two extended modules is the signed diagonal, hence injective with cokernel \(D^n\).
Their positive Tor groups vanish as in (7), giving zero first Tor for \(J\).
Second Tor for \(J\subseteq D^n\) vanishes by the dimension bound two and self-Tor for \(R\rightarrow D\), computed successively through \(A\).
The sum \(J\) is finitely generated and stable under exchange.
The extended relation modules of its finite free cover are projective and become finite dimensional over \(D\) by the first Tor just proved.
The finite-coordinate argument, (9) and the trace calculation now apply.

### Reduction to (11) and the right-module test

For alternating products ending in \(B\), contracting successively against \(D\) gives \(U\otimes_B D=D\).
Now \(BA\) is a left \(B\)-module and \(D\otimes_B BA=D\), so \(\operatorname{Tor}_1^B(D,D/BA)=0\).
Heredity passes this vanishing to the right submodule \(U\subseteq D\).
Thus adjoining \(A\) gives an injection by multiplication, with the reverse step identical.
Contracting the middle equal factors of \(XY\) and \(YX\) proves the identities in the two triple tensors by this injectivity.

The index-two criterion of C407 is for the actual ring \(S\) generated by both directions.
An odd solution over \(AB\) has inverse in \(BA\subseteq S\).
Conversely the paired generating list for (6) intertwines the exchange with \(u\mapsto\alpha(u)J\), since \(\alpha(J)J=hI_m\).
The class of \(K_A\) has rank \(m-n\) by (7) and first Tor vanishing.
Free stabilization can be enlarged to even size, so adding zero pairs preserves the action and yields free kernels of the same odd rank \(r=m-n\).
Their bases over \(D\) span the same kernel.
By (8) each row of \(U_A\) dies in \(A\otimes_R N\).
Right exactness applied to the \(B\)-presentation therefore expresses it in the rows of \(U_B\) over \(A\otimes_R B\).
Uniqueness over \(D\) puts the change of basis \(C\) in \(M_r(AB)\).
Applying the exchange twice yields \(U_B=\alpha(C)hC U_B\), so \(hC\) solves the equation since \(\alpha(h)=h\).
This construction permits a change of size and uses the linear span of products throughout.

For every size in (12), collecting finitely many left factors columnwise and using (2) and the right version of the inverse systems supplies \(P_0\).
Equality with \(D_H^r\) is allowed, as required for \(H=\{1\}\).
The subsequent conclusions use only (12) and therefore hold for every such choice.
Right multiplication by \(h\) preserves the right module \(Q\), allowing the conjugated inducing subgroup \(h^{-1}tHt^{-1}h\).
The induced quotients free in the opposite direction give the injections identifying \(P\otimes_R B=PB\) and \(Q\otimes_R A=QA\).
The columns of \(Y\) lie in \(QA\), giving \(YP\subseteq QA\), and \(XQ\subseteq PB\).
Thus \(P,XQ\subseteq E\).
The formulas \(\alpha(Y)=Xh^{-1}\) and \(h^{-1}\alpha(a)h=\alpha^{-1}(a)\) give the stated right semilinearity and \(\Psi^2(w)=wh\).
Since \(\alpha(PB)=hQA\), the map carries \(PB\) onto \(XQA\), and its square preserves \(PB\).

The quotient \(PB/E\) embeds in a right \(D_H\)-space, giving the first injection for (14).
The alternating-product Tor argument applies to \(PB\subseteq D^r\), and \(PB\otimes_B D=P\otimes_R D=D^r\).
The image lies in \(XQA\) and contains \(XQ\).
The exchanged argument uses \(XQA/E\), multiplication by \(Y\) on \(XQA\), and the generators \(P\) of \(PB\).
Thus (14) holds on both sides.
The exact sequence for \(P\subseteq E\) gives (4) over \(V\) for \(Z\), and right exactness gives both \(PB/P=P\otimes_R(B/R)\) and finite presentation of \(Z\otimes_R A\).
If \(Z\) is finitely generated then so is \(E\).
Its first Tor vanishes in both directions inside \(D^r\), and the two modules in (14) are finitely presented by base change.
The relation module therefore satisfies the right version of (9).
The resulting finite projective resolution extends exactly in positive degrees through \(A\), then through \(D\) by heredity and \(XQA\subseteq D^r\).
Multiplication by \(X\) is invertible over \(D\), and \(Q\otimes_R B=B^r\) gives dimension \(r\) in degree zero.
The even Euler characteristic proves precisely the claimed conditional parity.

### Source coverage and limits

I found the source coverage adequate for these uses.
I read Schofield's definition, theorem and short proof in the indicated original and accepted Theorem 2.4 without re-auditing the chain conditions it cites.
I used the recorded source inspections for Neeman and Ranicki, the bounded fractions and the algebraic projective trace, with the independent support review identified above.
I did not repeat the underlying derived-category, affiliated-operator or support-theorem proofs.
The [family in C410](../../claims/Yin_C_A0410_v1.md#decision-reviewed-tree-exchange-family) with [R352](Yin_R_A0352_v1.md#tree-exchange-family) supplies torsion-free examples with a surjective swap, trivial pair stabilizers and finite degrees \(q+1\) for all the stated parameters.
No conclusion chooses the denominator of that family, identifies every matrix in the product span with a single square factorization, or proves a generation theorem for \(K_1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Two factors](#two-factors) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Two factors](#two-factors) | [Statement](../../claims/Yin_C_A0436_v1.md#statement) | All hypotheses and assertions, both directions, arbitrary sizes in (12), all admissible choices and the two conditional tests. |
| [Two factors](#two-factors) | [Argument](../../claims/Yin_C_A0436_v1.md#argument) | Whole proof (1)–(14), including the finite presentation criteria, both tensor orders, stabilization, the right action and Euler characteristics. |
| [Two factors](#two-factors) | [Simultaneous localization](../../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) | Graph rings, vertex and division localizations, projective classes, block systems, averaging and the actual index-two norm criterion. |
| [Two factors](#two-factors) | [Graph and finite-index results](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Subgroups, division closures, coset expansions and index scaling for the unnormalized trace. |
| [Two factors](#two-factors) | [Schofield](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4) | ArXiv v1, pp. 2 and 4, both hereditary conditions, well-placed categories and Theorem 2.4. |
| [Two factors](#two-factors) | [First Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the actual and formal matrix localizations. |
| [Two factors](#two-factors) | [Bounded multipliers](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Finite families and injective simultaneous clearing on the two sides. |
| [Two factors](#two-factors) | [Projective trace](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Theorem 1.1 and Corollary 1.2(i) for finite algebraic projectives in both conventions. |
| [Two factors](#two-factors) | [Formal localization](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Successive localization and the equivariant map to the actual ring. |
| [Two factors](#two-factors) | [Trivial intersections](../../claims/Yin_C_A0370_v3.md#a-trivial-intersection-gives-an-actual-hilbert-tensor-product) | Hilbert space identification and bounded approximation in (3). |
| [Two factors](#two-factors) | [Coefficient separation](../../claims/Yin_C_A0036_v1.md#statement) | Coset argument only, checked directly in (2). |
| [Two factors](#two-factors) | [Exchange family](../../claims/Yin_C_A0410_v1.md#decision-reviewed-tree-exchange-family) | Applicability of the hypotheses to the entire stated family. |
