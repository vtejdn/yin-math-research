---
author: Yin
---

# Independent review of projective induction through one or two trees

## Finding

At 2026-12-15T14:48 UTC I completed the independent review for Yin of the [statement](../../claims/Yin_C_A0640_v1.md#statement) and [argument](../../claims/Yin_C_A0640_v1.md#argument) of C640 v1, working-tree blob `71f82613dc33339ff1108a915111cc5ddd09565b`.
I received the fixed candidates C640 and C639, their order of review, the research objective and the assigned scope.
I was a separate agent with no role in developing or repairing either proof.
I read C640 with its mathematical inputs first, without drafts, development discussions, author defenses or prior project review conclusions.
I reported initial findings on C640 and then on C639 before consulting the earlier independent findings on their dependencies.
I checked the relationships and bindings of the earlier findings used below and rely on them only for the unchanged inputs they cover.

The argument proves (4) and (5) under either stated tree hypothesis, (3) and (12) with the additional assembly hypothesis, the separate assembly assertion and all the unconditional geometric cases.
I found no unresolved mathematical premise in these implications.
The assembly assertion alone permits arbitrary finite pair stabilizers, whereas the two-tree rank argument uses a common bound on their orders.
This review covers the intermediate result for [A0005](../../tasks/Yin_T_A0005_v1.md#contract) and leaves the general contract open.

### Stabilizers, rings and restrictions

Subdivision enlarges the bound on finite pair stabilizers by at most a factor of four, by the actions on the two endpoint sets.
Replacing an isolated one-vertex tree by a fixed edge preserves stabilizers and supplies the edge required in the free-action arguments.
Under the first hypothesis the same common multiple of the auxiliary vertex orders works for all stabilizers and their subgroups.
The [tree presentations in C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) apply to arbitrary quotient graphs by [R341 v2](Yin_R_A0341_v2.md#whole-finding).
On a common finite set the free restrictions to an edge are isomorphic, so the choices along the spanning tree can be made in order of distance from a root and every remaining letter can be assigned a conjugator.
The kernel meets every conjugate vertex group trivially and acts freely without inversions.
I checked the relabeling in [C377 v9](../../claims/Yin_C_A0377_v9.md#separating-the-vertices) and [R304 v9](Yin_R_A0304_v9.md#whole-finding).
For attribution I also checked [Diekert and Weiß, arXiv v3, Theorem 3.19 and Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) and [Lemma 3.23 and Theorem 3.24, pp. 32–33](../../literature/pdf/DW13--arxiv-v3.pdf#page=32).
The latter theorem treats a finite graph.
The common multiple suffices for the permutation construction on an infinite graph, with no conclusion that its free kernel has finite rank.

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for the hierarchy, agreement, finite-index expansions and projection traces.
Starting with finite groups, each graph step has the incidence agreement of the vertex groups and a finite common denominator.
Every finite subgroup fixes a vertex after removal of inversions, so the successive least common multiples give \(d(K)=\ell(K)\).
Thus \(D=R_K\) is semisimple Artinian and the coset matrices give \(T=R_G\), (4) and \(d(G)\mid m d(K)\).
These steps require no sharp denominator for \(G\).

For [C398](../../claims/Yin_C_A0398_v1.md#conclusions) I used [R340](Yin_R_A0340_v1.md#whole-finding) for evaluation, localization, (3), (4) and its split graph resolution.
The support condition holds automatically on finite edges and by C399 v4 for the actual edge closures inside \(K\).
The graph on finite stabilizers first gives the vertex localizations and generation of \(K_0(D_J)\) from finite subgroups.
In the next graph the edge localizations make the two vertex extensions agree on each edge after the prescribed conjugation.
This gives \(R\to A\), and the composite localization of C398 gives \(R\to D\).
The projective classes from the vertices lift through their group rings, so \(K_0(R)\to K_0(A)\) is onto.
The split resolution induces projective terms from semisimple vertex and edge rings, proving heredity of \(A\).
For \(R\) the stabilizer group rings are hereditary by the auxiliary tree resolutions, giving global dimension at most two.
The same reasoning applies to \(B\) when present.

Finite-index expansion over the intersection identifies the ring generated with any commensurable subgroup in the same class.
For the tensor formulas I checked both sides of [C436, (2)–(3)](../../claims/Yin_C_A0436_v1.md#the-two-rings-as-modules) with [R378](Yin_R_A0378_v1.md#two-factors).
A [bounded common multiplier](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) leaves disjoint coset supports.
For the two directions the free subgroups \(H_0,V_0\) have trivial opposite intersections even after conjugacy, since the intersections are finite.
The two simultaneous cutoffs act injectively on the finite coefficient spans on their respective sides.
On each double coset the products of bounded coefficients give the tensor of the Fourier vectors under the bijection \((h,v)\mapsto hkv\).
The algebraic tensor embeds in that Hilbert tensor product and distinct double cosets are orthogonal.
This proves both multiplication injections.
A free \(R\)-resolution stays free on restriction, giving the asserted tensor and Tor computations and the vanishing above degree one.

### The two finiteness arguments and the fixed class

For a map between modules satisfying (V), its image has zero tensor as a quotient and zero first Tor as a submodule by heredity.
The Tor sequences then give both vanishings for the kernel and cokernel.
For a map between finitely presented modules, lift it to finite projective presentations and form the difference with the relation map of the target.
The image is projective by heredity, so the kernel of this difference splits off a finite projective and its quotient by the source relations is finitely presented.
Finite-index expansion reflects (V) on restriction, and induction preserves it by freeness over the subgroup closure.
I checked [Schofield, arXiv v1, p. 2](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [Theorem 2.4, p. 4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4).
Over a free subgroup of finite index the full subcategory of finitely presented modules satisfying (V) is exact abelian and closed under extensions.
Every nonzero object of this subcategory has projective dimension one since a projective embeds on extension.
The theorem gives finite length there, and strict chains stay strict under restriction.
For a normal subgroup the orbit sum of a simple subobject downstairs is invariant and therefore exhausts a simple object upstairs.
Averaging a splitting over the cosets and passing to the normal core give both semisimplicity assertions.

For the hereditary finiteness observation the coordinates on the projective preimage outside the finite support of the given relations factor through the submodule with zero tensor.
They vanish by adjunction and the inclusion into the larger ring, so the splitting restricts to a finite free module.
Consequently intersections with finite sums of simples are finite semisimple objects when the submodule satisfies (V), and they exhaust it.
Extending a maximal independent family of simples from the submodule gives its splitting inside an arbitrary sum.

On restriction to a first-tree stabilizer each double-coset term of the induced module uses only finite-index operations and transport.
In the simple case the pullback splits over the vertex term by these restricted splittings and over the induced module by the fixed vertex of \(H_0\).
Thus the submodule is a summand of a sum of induced modules with finite projective resolutions of length at most one.
Finite generation limits this to a finite sum.
For coefficients of finite length the top quotient is then finitely presented, and lifting its relations gives finite generation of the next intersection down.
This verifies the descent of [C440](../../claims/Yin_C_A0440_v1.md#finite-generation-inside-the-first-localization) checked in [R382](Yin_R_A0382_v1.md#commensurated-vertex).
The inverse systems used here come from adjoining solutions of finite invertible systems in the free subgroup closure.
Modulo the original free module their classes are quotients of the corresponding cokernels with zero tensor and lie in the fraction module with zero first Tor.
The kernel is finitely presented by the hereditary observation, as required in [C436](../../claims/Yin_C_A0436_v1.md#the-module-preserved-by-the-exchange).

In the fixed-class proof the sum \(P\) preserves the zero tensor of \(P'/U_0\) by transport, commensuration and right exactness.
Since \(eU_0\subseteq P\), the map \(p\mapsto ep+P\) carries \(P/U_0\) onto \(E/P\).
The embedding of \(E/U_0\) in \(A^{lm}/R^{lm}\) gives zero first Tor by heredity over \(\mathbb CH\), the multiplication isomorphism and first self-Tor at the vertex localization.
Hence \(E\) extends exactly to the required free \(A\)-module, and the preceding finiteness proof applies to its quotient.
The idempotent summand \(eE\) has a finite projective resolution of length at most one over \(R\).
A finite free \(\Gamma\)-cover has finitely generated projective kernel over \(R\), and averaging a splitting over \(Q\) makes it projective over \(\Gamma\) since the discrepancies between representatives act by \(R\)-scalars.
The isomorphism \(\Gamma\otimes_R A=\Lambda\) gives the exact extended resolution of \(e\Lambda^l\) and its Euler class.
The same averaging gives heredity of \(\Lambda\).
Uniqueness for \(A\to D\) respects conjugation and the coset products, so the injective square matrix localization \(\Lambda\to T\) gives the last lift by [C407](../../claims/Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) and [R349](Yin_R_A0349_v1.md#simultaneous-localization).

In (I) the induced summands for a simple coefficient embed on extension to \(B\) by freeness over \(\mathbb CV_0\).
Projection outside the support of a finite generating list after extension therefore vanishes already over \(R\).
For a composition series, \(Z/Z_i\) embeds in a module free over \(\mathbb CV_0\), so the extensions of the intersections inject.
They have zero tensor with \(D\) through \(A\), hence are finitely presented by the hereditary observation over \(B\).
Taking successive cokernels gives the hypothesis for each simple step.
For the second test, the difference of two induced projective classes permits addition of the subtracted projective and a complement of the positive one.
A common stabilizing projective over \(A\) can be complemented to a free module, so only summands from \(R\) need be added to \(Y\).
The displayed basis matrix has Schur complement \(-UC=-I_a\).
The map to \(A^b/F'\) vanishes by the free restriction of that quotient to \(V_0\), and the basis and Tor hypotheses give (V) for \(Y/R^b\).
Applying (I) and removing the projective summands proves finite presentation.

### The exchange and the dual of the relations

For the simultaneous ring \(S\) I checked the replacement of free factorization in C407 by [C398, (3)](../../claims/Yin_C_A0398_v1.md#projective-factorizations-and-the-two-grothendieck-groups).
For a zero expression \(aF^{-1}b\), elimination gives the bordered matrix rank equal to the size of \(F\).
In the resulting projective factorization the section \(ZF^{-1}\) of \(X\) leaves a complementary projective over \(S\) of dimension zero.
Its defining idempotent over \(S\subset U_K\) vanishes by faithfulness, so \(X,Z\) are invertible as projective maps over \(S\).
Any map inverting the specified projective maps preserves the identity \(aF^{-1}b=YW=0\).
Block triangular products and sums linearize every difference of expressions, which gives the required universal property.
I used [Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) at its recorded scope including maps of finite projectives, passing to the opposite ring for the right-module convention.
Multiplication and first self-Tor suffice since tensoring a free \(S\)-presentation over \(A\) preserves the kernel inclusion by the multiplication isomorphism for \(S\)-modules.
Heredity passes to \(S\) and then to \(\Lambda\) by averaging.
Here \(\Lambda\to T\) is again an injective localization at square matrices, this time from \(R\), since the extension to \(D\) agrees on the generators of \(S\).
This is the map to which the projective class lift of C407 applies.

I checked the modifications of [C439](../../claims/Yin_C_A0439_v1.md#relation-bases-in-a-finite-extension) against the earlier free case in [R381](Yin_R_A0381_v1.md#tree-exchange).
For \(M_0|_S=S^{1\times n}e\), adjoining the rows for the systems computing \(ev=v\) imposes all relations needed for the map from \(D^{1\times n}e\) to \(D\otimes_R W\).
The systems for the coset translates start from generated rows and their conjugate matrices stay invertible.
Multiplication therefore inverts this map, giving the evaluation in (6) with its left \(T\)-action.
Right exactness gives \(D\otimes_A L=M\), and heredity and the inclusion in \(D^n\) give zero first Tor.
The kernel \(U_A\) is projective, extends to \(U\) and is finitely generated since its split embedding in a free module has finite coordinate support after extension and \(A\subseteq D\).
The argument for \(U_B\) uses the other presentation.
The multiplication \(AB\otimes_B D=D\) follows from \(A\otimes_R D=D\).
Together with first self-Tor this kills \(\operatorname{Tor}_1^B(D/AB,D)\), hence also \(\operatorname{Tor}_1^B(D/AB,N)\) by heredity.
This proves \(A\otimes_R N\hookrightarrow M\), and the reverse order gives \(B\otimes_R L\hookrightarrow M\).

Adding a complement over \(R\) to the subtracted class in the expression for \([U_A]\) and stabilizing by a free module realizes \(U_A\) as induced, with the added rank made divisible by \(m\) by adding zero orbits.
For the resulting \(J=pJ\) the coefficients of \(gJ=C_gJ\) are unique with \(C_g=C_gp\).
For \(g\) exchanging the classes, the relations vanish in \(B\otimes_R L\) by the second injection.
Tensoring the \(A\)-presentation on the left by \(B\) expresses them with coefficients in \(BA\), retained under right multiplication by \(p\).
Thus the dual action in (7) has \(X_g\) in \(AB\) for the exchanging coset and in \(A\) for \(G_1\).
On \(K\) it is ordinary right multiplication.
In (8), replacing a representative \(t\) by \(tk\) cancels \(k\) by \(D\)-linearity, and left translation of the representatives gives \(G\)-equivariance.
The coefficient of \(t_q\) on the right in \(f(u)=\sum_q t_qd_q\) is \(d_q=\pi_D f(t_q^{-1}u)\).
Projection commutes with conjugation by \(G\), so right multiplication by \(g\) induces precisely (7).
This identifies the dual as a right \(T\)-module.

### The two extensions of the intersection

Every inverse translate of a chosen left factor belongs to \(F'\) because the list includes representatives for \(G_1/K\) and \(K\) acts by right multiplication.
The identity \(X_g\alpha_g^{-1}(p)=X_g\) then gives both inclusions in (9).
For (10) the quotients by the translates of \(F'\) embed in transports of \(A^r/F\).
Each inducing subgroup has conjugates commensurable with \(H\), so their intersections with \(V_0\) are trivial.
Thus \(pA^r/P\) embeds in a finite sum of modules free over \(\mathbb CV_0\).
Adding the complementary summand and applying heredity gives projectivity on restriction for \(A^r/P\) and \(F/P\), proving the \(B\)-injection.

The kernel of \(1-p\) on \(F/R^r\) with target \(A^r/R^r\) is \(F'/pR^r\), since \((1-p)f\in R^r\) implies \(pf\in F'\).
It satisfies (V), so \(F'\) extends to \(pA^r\).
The translates have the same multiplication isomorphism and zero first Tor by restriction inside \(D^r\).
Since all contain \(pR^r\), the vanishings for their quotients pass to the intersection inside \(pA^r/pR^r\).
This gives the \(A\)-identity in (10).
For the remaining finite presentation step the quotient to test is \(F/(P+R^r)\).
It embeds in
\[
            pA^r/P \ \oplus\ (1-p)A^r/(1-p)R^r ,
\]
whose second summand splits off the induced \(A^r/R^r\).
Hence the quotient restricts to a projective over \(\mathbb CV_0\), giving the asserted injection of the extensions of \(P/pR^r\) and \(F/R^r\).
The former has zero tensor with \(D\) through \(A\), so hereditary finiteness over \(B\) and (I) give finite presentation over \(R\).

The two factors of \(E=PB\cap(PB\cdot t)\) are exchanged because \(t^2\in G_1\).
The inclusion \(pA^r\cdot t^{-1}\subseteq PB\) puts \(P\) and its translate in \(E\).
The quotient \(PB/E\) embeds on restriction to \(H_0\) in a right \(D_{H_0}\)-space and has zero first Tor there by heredity and first self-Tor.
The right-module version of the multiplication argument uses \(D\otimes_B BA=D\), so \(PB\otimes_R A\) embeds in \(pD^r\).
The image of \(E\otimes_R A\) lies in \((P\cdot t)A\) and contains \(P\cdot t\).
Transport now gives both identities in (11).
Consequently \(Z=E/P\) satisfies (V) on restriction to \(V\) and has finitely presented extension to \(A\).
Projectivity of \(F/P\) over \(\mathbb CV_0\) justifies the injection into \(F\otimes_R(B/R)\) using the left induced description of \(B/R\).

### Weights, duality and finite generation

For [C435](../../claims/Yin_C_A0435_v1.md#statement) I used [R377](Yin_R_A0377_v1.md#intrinsic-edges), including the scalar rank test with arbitrary fibers, and checked the finite restriction to [C397, (1)](../../claims/Yin_C_A0397_v1.md#statement) with [R339](Yin_R_A0339_v1.md#strict-free-rank).
This application uses finitely many free letters with scalar matrices, one letter per active incidence in the quotient, after the path units are removed.
I checked the descent under strict expansion in C435, where the auxiliary difference equations have one free diagonal parameter.
A violating assignment for the augmented system has zero intersection with the old inputs by the strict inequality.
After normalizing that parameter its old entries then lie in the group ring because the assignment is a graph of complex linear maps.
The converse strict presentation applies to \(F_0\) since it embeds in a \(D_{H_0}\)-space and \(H_0\) acts freely on the opposite tree.

I compared the two counts with [C437](../../claims/Yin_C_A0437_v1.md#argument) and [R379](Yin_R_A0379_v1.md#neighboring-maps).
On \(\mathcal X\) the free finite-index restrictions give the same intrinsic spaces on passage to intersections.
Each \(J\)-orbit of \(c\) splits into \([J:J_0]/|J\cap H_c|\) free-subgroup orbits, since the finite stabilizer acts freely on \(J_0\backslash J\).
This gives (13), scaling under restriction, additivity on split sequences and a positive lower bound \(1/\ell(K)\) for nonzero finite objects.
For the sufficiency in (14) the labels are instead \(K/L\), with \(L\) free of finite index in one \(H_c\).
Every \(V_z\) acts freely on these labels.
The slice at \(L\) counts the \(L\)-orbits of the scalar test without a stabilizer factor.
Local finiteness ensures that the neighboring images still have finite support modulo \(L\).
The finitely many pair orbits permit finite semisimple envelopes by taking summands containing the chosen vectors.

Both maximizations use supermodularity of intersection and a modular size strictly increasing on inclusions.
Discrete bounded values give a greatest maximizer by taking sums, and the negative slope of the maximum away from its finitely many breaks integrates to the full intersection value.
For the first maximization both functions on invariant subobjects scale by the index, by freeness on \(K/L\) and (13).
The greatest maximizer on a normal subgroup is invariant, so restriction recovers it from upstairs, and the normal core handles other subgroups.
Across an edge the source loss in size equals the target gain by the quotient isomorphism.
Each source intersection quotient maps injectively into the corresponding target quotient.
Thus the greatest target maximizer contains the neighboring image.
Integration gives the scalar inequality for every finite \(L\)-equivariant choice, with the same factor \(1+\epsilon\) when present.
Restriction to \(D_L\) identifies the unit maps for extension to \(A\), and the two terms are free over \(\mathbb CL\).
This proves sufficiency and the asserted injection and Tor vanishing in (15).

For necessity use the actual vertices \(c\).
The intrinsic spaces at \(c\) give compatible split summands on restriction to \(L_c\), since \(L_c\) acts freely on the opposite tree.
Their supports have finitely many pair orbits by finite presentation and C435.
Dividing the resulting dimension inequality by \([H_c:L_c]\) counts each pair orbit with weight \(1/|H_c\cap V_z|\).
Summing over \(c\) gives exactly the two sides of (14).

Transposition of a finite projective presentation invertible over the closure defines exact involutive first Ext duality on the finite objects satisfying both vanishings.
The transpose is injective by embedding its projective source on extension.
The same proof works over \(A\) for the corresponding class with respect to \(D\).
For a finite assignment the resolution extends exactly in positive degrees over \(A\) by free restriction, and is split acyclic over \(B\) by (V).
The two ways to extend it to \(D\) therefore give the required vanishings over \(A\).
Projection of functionals to the common stabilizer ring pairs the inverse coset bases.
For left coset representatives \(a\) of \(J\) in the source stabilizer and \(x\) in that stabilizer's group ring, the partition into right cosets \(Ja^{-1}\) gives \(\sum_a \pi_J(xa)a^{-1}=x\).
This makes the transfer and balancing quotient transposes with no index factor, also on projective summands.
The reversed map is the dual after extension by the finite projective Hom identities, and free restriction with C435 gives invariance of the weight.
Thus a surjection gives the reversed weight bound, and failure of surjectivity gives a violation of (14) for the dual.

For the ball decomposition the inverse image of the submodule satisfies (V) by the injection of the black sum and closure under extensions.
The ball intersections are kernels over the central stabilizer, and finite-index induction handles the neighboring sums.
The complements therefore exist equivariantly.
In a finite relation one can absorb a term at \((w,s)\) when \(d(v,w)+s\le r\), without changing the nonzero class of the term at \((v,r)\) modulo its smaller neighboring balls.
After absorption, equality in the distance bound at a farthest outward boundary vertex would put both centers on its path from the root and force another absorption.
The chosen term must vanish on the outward boundary, so by parity it lies in a smaller neighboring ball if the radius is positive, and vanishes altogether at radius zero.
The radius-one elimination then leaves the single-vertex quotient and induced simple summands, each of the latter detected by extension to \(A\).

For the quotient, finite witnesses modulo \(F_*\) suffice after extension because the finite target choices split on each vertex.
Increasing a maximizing \(S\) by the preimage of a violation of (14) on the quotient would increase the deficit.
Failure of surjectivity onto \((\partial S+F)/F\) gives a dual violating assignment whose annihilators decrease the source weight less than the target weight, again increasing the deficit.
These arguments apply to kernels and cokernels by heredity and the two vanishings.
The witnesses therefore lie in the extension of \(S\), which maps onto the extension of \((\partial S+F)/F_*\).
The weight bound and strict expansion give \(\epsilon\nu(F)\le(1+\epsilon)\nu(F_*)\).
Since each further simple summand contributes at least \(1/\ell(K)\), this proves finite generation.

### Fraction layers and the Euler class

I checked the adaptation of [C438](../../claims/Yin_C_A0438_v1.md#argument) with [R380](Yin_R_A0380_v1.md#vertex-fractions).
For \(D_J/\mathbb CJ\) both vanishings follow from the multiplication and first self-Tor identities.
They pass to the coset sum, successive socles and quotients by the image and kernel tests and filtered unions.
Under normal restriction the sum of translates of a simple downstairs is finite semisimple and descends by averaging.
The reverse inclusion uses semisimplicity on restriction.
Passing to the normal core gives the same filtration for all commensurable choices here.
It is a bimodule filtration by transport, and free-subgroup inverse systems of finite length exhaust it.
The steps and tails are free on the left over \(\mathbb CH_0\) by the free action on \(K/J\).
This keeps the filtration exact after tensoring by \(F\), and a presentation of \(F\) gives (V) over \(V\) for each required cokernel.

For \(kb=y\), the common double-coset block of \(k\) is a single coset on either side.
Expansion over the finite-index intersection identifies both decompositions on every other block as well, so projection onto \(kD_{V_b}\) respects the socle filtration.
For an actual edge \((b,w)\) the matching of labels modulo \(J=V_b\cap V_w\) is bijective because the free \(H_0\)-action uniquely determines the translation to each chosen representative.
With matched representatives the second factor is the identity on the common layer.
Changing them only composes with invertible translations.

In the second maximization the size is the unweighted sum of dimensions of the complex subspaces and the intersection function uses (13).
Each \(y\) with \(Kb=Ky\) has \([V_b:J]\) labels on restriction.
Normality makes the greatest maximizing family repeat on those labels by transitivity.
Both functions scale by that same index on repeated families, and the normal core again gives the general case.
Along an edge the size loss equals the gain separately on each matched pair by rank and nullity.
The corresponding intersection quotients inject because of the bijection and the isomorphisms on the second factors.
Thus the maximizing complex subspaces respect each \(C_a\).
Summing at full stabilizers counts each \(H_0\)-representative once, so integrating (16) gives the same strict factor in (14) on every layer.

The properties in (15) pass to all tails by extensions and directed unions.
Since the second Tor with \(A\) always vanishes, \(Z/Z_i\) inside a tail has zero first Tor.
Consequently \(Z_i\otimes_R A\) embeds in the specified finitely presented module and has zero tensor with \(D\) through \(B\).
Hereditary finiteness and right exactness then give finite presentation after extension for each successive quotient.
The preceding finite generation result applies on each layer.
Once the images exhaust the finite generating set after extension, \(Z/Z_i\) has zero tensor and embeds in a tail detected by extension, so \(Z=Z_i\).

This proves finite generation of the original \(E\).
The first kernel of a finite \(\Gamma\)-cover extends to finite projectives over \(A,B\) by (11) and the Tor vanishings, embeds on extension to \(A\) and has zero first Tor there by its inclusion in a free module.
The second finiteness test makes it finitely presented over \(R\).
The next kernel is finitely generated projective over \(R\) by the dimension bound two, hence over \(\Gamma\) by averaging.
Extension through \(B\) resolves \(PB\) and remains exact in positive degrees over \(D\) by heredity and first self-Tor.
The identification \(\Gamma\otimes_R D=T\) and multiplication in (7) identify the final module with \(U^\vee\) over \(T\).
The Euler class lifts this right module, and (8) and naturality of finite projective duality under extension give the left class of \(U\).
Subtracting from \(a[T]\) in (6) lifts \([M]\), completing (5).

### Ordinary induction, assembly and trace

I checked [BLR08, Theorem 1.5(i)](../literature/BLR08/Yin_U001.md#blr08-u001) on printed pp. 60 and 75 and [LR05, Proposition 70 and the implication on pp. 749–750](../literature/LR05/Yin_U001.md#lr05-u001) against the cited editions.
The field \(\mathbb C\) is regular with all finite orders invertible.
The colimit over the orbit category of finite subgroups is a quotient of the direct sum, with maps to the group induced by inclusions.
The correction \(h\mapsto g_0^{-1}hg_0\) for \(gH\mapsto gg_0J\) in the source record is necessary and agrees with the subgroup convention in LR05.
The ordinary assembly hypothesis thus gives integral surjectivity to \(K_0(\mathbb CG)\).
Composition with (5) gives generation over \(T\).

A finite-group projective has trace its ordinary regular-representation rank divided by the subgroup order, preserved under induction by the coset decomposition.
Additivity and the projection trace group of C399 v4 give \(d(G)\mid\ell(G)\), and finite-subgroup averages give the reverse divisibility.
I checked [KLS17, Definition 1.2 and Theorem 3.7](../literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) against the journal edition, pp. 661 and 670–671.
Here \(T\) is the actual semisimple Artinian division closure.
Finite group algebra projectives split into sums of ideals generated by scalar minimal projections.
The kernel of a matrix over \(T\) is a split projective whose extension to \(U_G\) is its affiliated kernel, so its projective decomposition gives (3) also for rectangular matrices.
This verifies the projective implication directly and avoids the unresolved general \(G_0\) passage in the source.

For the [assembly assertion](../../claims/Yin_C_A0640_v1.md#two-tree-assembly), a finitely generated \(J\) has the specified connected initial union of translates.
Every finite subcomplex can be joined to it and saturated with only finitely many additional cell orbits.
Each resulting \(Y\) is locally finite since each oriented edge orbit gives at most one orbit under a finite vertex stabilizer at the given origin and the two directions of a square determine it.
The links are simple bipartite graphs and hence flag.
I checked [Lea13, arXiv v3, Theorems B.8 and C.9](../literature/Lea13/Yin_U001.md#lea13-u001), including the universal-cover implication of the latter proof.
The cover is CAT(0), of dimension at most two and proper since the extended combinatorial distance has Lipschitz bound \(\sqrt 2\) and cells have bounded diameter.
The path group acts by lifts, and its kernel over \(J\) acts simply transitively on each vertex fiber.
The action therefore has finite stabilizers and finitely many cell orbits.
Finitely many vertices in bounded balls then give properness of the action.
Every kernel loop is compact in a locally finite complex and contracts in a product of two finite subtrees contained at a later stage.
This proves the colimit identity even with noninjective transition maps.

I checked [Weg12, arXiv v2, Theorems 1.1 and 3.4](../literature/Weg12/Yin_U001.md#weg12-u001), [Weg15, arXiv v3, Examples 2.14 and 2.16 and Proposition 2.17](../literature/Weg15/Yin_U001.md#weg15-u001) and [BR07, arXiv v1, Example 2.4 and Remark 3.3](../literature/BR07/Yin_U001.md#br07-u001) at the cited passages.
The proper cocompact actions give the assertion with finite wreath products.
That stronger property survives both directed colimits and passage to finite-index overgroups.
Taking the trivial wreath factor and the trivial additive-category action gives the ordinary assembly used above.
This argument needs no approximation of kernel dimensions along those maps.

### Geometric hypotheses and source limits

I checked [C441](../../claims/Yin_C_A0441_v1.md#the-cocompact-case) with [R383](Yin_R_A0383_v1.md#tree-geometry) for the geometric steps before its torsion-free rank conclusion.
A normal core retains cocompactness and the finite stabilizer bound.
A finite tree gives a fixed finite-index class.
Otherwise each coordinate stabilizer acts cocompactly on the opposite infinite tree and has an infinite free subgroup of finite index acting freely there.
The resulting lines and finite vertex-orbit counts give either a unique coarsely dense line or bushiness with bounded valence.
In the quasi-isometry defined by an automorphism, bounded increments have only finitely many possible lifts by properness, giving the coarse inverse and the uniform error on orbit points even with nontrivial point stabilizers.
I checked [KKL98, author version, Theorem B and Remark 1.4](../../literature/pdf/KKL98--author.pdf#page=2) and the [coarse types on p. 9](../../literature/pdf/KKL98--author.pdf#page=9).
The bushy factors have coarse type I and the remaining factor has Euclidean cones.
Bounded projection error in the bushy coordinates and the lower quasi-isometry bound give finite vertex orbits in both directions, proving the required commensurability.
This also handles a single bushy coordinate without requiring a product approximation on the line.

For two lines the oriented subgroup has finite translation kernel \(N\).
In its finite-index centralizer of \(N\), commutators lie in a finite central subgroup of \(N\), so the powers of the basis lifts with exponent \(|N|\) commute and generate a finite-index free abelian subgroup.
Its normal core remains free abelian of finite rank.
I checked the fraction field identification using [C399 v3](../../claims/Yin_C_A0399_v3.md#conclusions) with [R341 v3](Yin_R_A0341_v3.md#whole-finding), taking the trivial kernel and a free abelian quotient.
The \(\Gamma\)-span of an \(L\)-basis is finite over \(P\), embeds into the original \(L\)-space and contains a basis, so localization recovers that space.
The Laurent polynomial bounds in [C457](../../claims/Yin_C_A0457_v1.md#a-preserved-module) and [R399](Yin_R_A0399_v1.md#abelian-denominators) give the finite resolution by Noetherianity, dimension shifting and averaging, including rank zero.
Restriction to \(P\) and localization to \(L\) then give the claimed Euler class.

For the infinite commensurated subgroup the two finite-index intersections preserve finite generation, infinitude and commensuration.
Its free action on the other tree gives an invariant axis hull because powers preserve axes.
Generator paths give finite quotient and freeness gives local finiteness there.
Along the first hull, \(B_v\) fixes both endpoints and has finite index in \(B\).
Its cocompactness and the finite fibers of the \(L_v\)-orbit map imply \([L_v:B_v]<\infty\).
The finite edge orbits and commensurable endpoint stabilizers imply local finiteness, and the slice argument gives cocompactness on the product.
In the finite-stabilizer alternative the finite quotient of the orbit hull gives a common bound there, so a point suffices for the other factor.
For passage back to \(G\), [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) give reflection of each actual inverse in a finite expression.
Hence every matrix idempotent descends to one such subgroup, and its finite-subgroup projective expression extends to \(T\).
The product and finite-index assertions of C399 v4 supply semisimplicity for the ambient group independently.

Finally I checked [KL09, arXiv v1, Theorem 1.6 and Corollary 1.7](../../literature/pdf/KL09--arxiv-v1.pdf#page=3) for the two bounded valence bushy factors.
The factor stabilizers have finite index and cobounded quasi-actions, and the induced isometries allow permutations.
The uniform quasi-conjugacy bound and finite word balls force finite stabilizers of points, even with torsion.
Suppressing valence-two vertices preserves the isometries and cocompactness since bushiness bounds the lengths of those chains.
The kernel of the factor permutation thus gives the required componentwise action.

I found the source identifications adequate at these scopes, including the finite-graph attribution above.
I accepted established source results at the indicated statements and applications and reused the recorded source inspections for their stated foundations.
I did not re-audit the complete external proofs or make a priority or formal verification assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0640_v1.md#statement) | Both lifting hypotheses, (3)–(5) and (12), ordinary assembly with finite pair stabilizers, the stated finite-index overgroups and geometric consequences with their respective hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0640_v1.md#argument) | Whole proof including (6)–(11), projective stabilization, dual action, both counts and maximizations in (13)–(16), fraction layers, Euler class, path groups, colimits, geometry and source interfaces. |
