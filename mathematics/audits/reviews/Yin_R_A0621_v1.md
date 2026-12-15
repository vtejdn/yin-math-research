---
author: Yin
---

# Independent review of finite extensions of groups acting on two trees

## Finding

At 2026-12-15T18:58 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0670_v1.md#statement) and [whole argument](../../claims/Yin_C_A0670_v1.md#argument) of C670 v1 at Git blob `a78ad76e6773e4c6ff81547a0dfb58da6fab0b89`.
I worked in a separate context with no role in developing or repairing the proof.
I received the fixed input, scope and applicable rules without drafts, development discussions, author defenses or a prior verdict on C670.
I formed my initial assessment from the argument and its mathematical inputs, checking the uses of C669 directly before its review was available to me.
The file of the upstream C667 also displayed its assessment when I read its proof.
I reported my initial finding before consulting earlier independent review records and then checked their bindings and applicability.

The proof establishes (3)–(7), the full comparison for every nonempty finite collection of pairs, and both projective surjections and the stated ring and trace conclusions for every finite-index overgroup.
I found no unresolved mathematical premise.
The [bounded-torsion question](../../tasks/Yin_T_A0005_v1.md#contract) and [torsion-free question](../../tasks/Yin_T_A0001_v1.md#contract) use these same complex coefficients, left convolution, canonical group trace and unnormalized matrix trace.
The hypothesis on the subgroup acting on two trees remains essential to this proof.
This review makes no completion assessment for either Task.

### The single-tree inputs

Subdivision costs at most a factor of four by the permutation actions on two endpoint sets.
Each finite subgroup of \(K\) then fixes a pair, by the centers of the two finite orbit hulls.
A vertex stabilizer acts on the opposite tree with the same bound on finite vertex stabilizers.
The [permutation construction of C640](../../claims/Yin_C_A0640_v1.md#coefficients-at-a-vertex) with [R590](Yin_R_A0590_v1.md#finding) gives the finite-index free subgroup even for an infinite quotient graph, by using a common multiple of the stabilizer orders.
The two tree resolutions give global dimension at most two on both sides.
[C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) gives the actual semisimple regular closures, the subgroup support property and the finite-index expansion.
The [vertex calculation of C657](../../claims/Yin_C_A0657_v1.md#vertex-and-graph-localizations) with [R607](Yin_R_A0607_v1.md#finding) identifies the inversion lists by passing to the normal core inside each vertex group.
The [products in C666](../../claims/Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) with [R617](Yin_R_A0617_v1.md#finding) give hereditary rings and (14) of C669 by using the pair as the full list and each tree as a sublist.

For each single tree the [orbit hull in C665](../../claims/Yin_C_A0665_v1.md#the-graph-case) has stabilizers commensurable with \(L\).
Projection of a fixed vertex into this hull puts a power of an elliptic commensurator element in \(L\).
Thus the first option of C669 applies separately to either tree, since opposite free supports meet trivially after every conjugation.
I checked the [generators of C656](../../claims/Yin_C_A0656_v1.md#generators-of-the-thick-subcategory) with [R606](Yin_R_A0606_v1.md#finding) and the [component calculation of C665](../../claims/Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) with [R616](Yin_R_A0616_v1.md#finding).
Finite support of each matrix permits the use of finitely generated free groups, with the trivial subgroup contributing zero cones.
For two choices at a vertex, intersect a support in the first with the second free subgroup.
Restriction to this finite-index intersection preserves finite sums of selected simples by C665.
Averaging splits the original module off the induced restriction, proving the comparison of additive closures in both directions.
No bound on these indices or on the valence is needed.

For any generator \(Y=\operatorname{Ind}_L^K V\) the differential remains injective over \(A_T\) by inclusion in \(D_K\), and is invertible there when \(L\) fixes a vertex, by the corresponding subgroup closure.
For \(L\) acting freely I checked the unit on the **whole** \(Y\) using the initial spaces in the [proof of faithful flatness in C666](../../claims/Yin_C_A0666_v1.md#faithful-flatness).
The abstract unit for extension from \(P_L\) alone directly tests only \(V\).
Fix a vertex orbit representative \(v\) for \(K\), take representatives \(x\) of the \(L\)-orbits in \(Kv\), and choose \(u_x x=v\).
The cosets \(k u_x L\), \(k\in K_v\), exhaust \(K/L\) without repetition since \(K_v\cap u_x L u_x^{-1}=1\) and the \(x\)'s distinguish the double cosets.
In the full restriction diagram with \(H=L\) and \(N=V\), the embedded initial space at \(v\) is \(\bigoplus_x D_{K_v}\otimes_{\mathbb C} V\).
On its group algebra subspaces the embedding sends \(k\otimes w\) in block \(x\) to \(ku_x\otimes w\).
This identifies the unit on \(Y\) and proves its injectivity.
For opposite supports the [unit calculation before C669 (16)](../../claims/Yin_C_A0669_v1.md#supports-occurring-in-both-families) also suffices.

I checked [C667 (23) and (34)](../../claims/Yin_C_A0667_v1.md#statement) with [R618](Yin_R_A0618_v1.md#finding).
The graph projection calculation there gives splitting for simples over a freely acting subgroup.
For the support test one needs both conditions in C665 (2).
The spectral cutoff of a nonzero intertwining block has finitely many intersection orbits by (35) and full axis hull on both sides by the reducing support argument.
A free vertex orbit for each group then forces both indices to be finite.
Consequently the extensions for noncommensurable classes cannot share a simple constituent.
The [length theorem of Schofield, arXiv v1, pp. 2 and 4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4) applies over the opposite ring since the ring is two-sided hereditary, the full exact abelian subcategory is extension closed and nonzero finite projectives survive extension.

### The invariant line and Laurent torsion

I checked [C668 (1)–(2) and the branching alternative](../../claims/Yin_C_A0668_v1.md#the-two-possibilities-for-a-commensurator) with [R619](Yin_R_A0619_v1.md#finding).
In the branching case the finitely generated subgroup acts cocompactly on the product of the two locally finite leafless hulls.
The quotient by its finite action kernel is a discrete cocompact lattice in the product of its projection closures, with dense individual projections.
I checked [Monod and Shalom, author version, Theorem 4.1](../../literature/pdf/MS04--author.pdf#page=22) and the conventions on pp. 1–2 and 26.
After restriction to the fixed subtree of that kernel, the non-elementary action on a simplicial tree admits the asserted continuous extension through one factor.
The compact vertex stabilizer in that factor has finite vertex orbits, forcing a fixed vertex for the corresponding slice subgroup.
Its nonabelian free subgroup acts freely on the other target tree, forcing the other direction.
This is the matching used for branching supports, with no valence condition on the target.
In the line case the characteristic subgroup in the pointwise stabilizer and the center of the normal core in C668 supply both required normal factors.
The translation character is available on every axis of \(z\) because \(F\) centralizes \(z\).

For (4), \(F\le hLh^{-1}\) follows from normality and \(F\le L\).
An element of \(H_0\) outside \(F\) translates on the invariant line, excluding it from \(hLh^{-1}\).
There are finitely many \(H_0\)-orbits on \(H/L\), and every stabilizer there is exactly \(F\).
The coset decomposition of each restricted generator therefore gives the stated \(W\otimes_{\mathbb C}P\) terms by finite-index restriction of selected simples.
I checked [Webb, Lemma 4.3.7](../../literature/pdf/Web16--author.pdf#page=65) for adjunction and transitivity, and the finite group comparisons on pp. 67 and 84.
For arbitrary groups the map \(a\otimes w\mapsto ah\otimes w\) identifies the summand with the orbit of \(hL\) by the transported action and coset basis.
This agrees with the [corrected conventions for Nucinkis, pp. 26–27](../literature/Nuc18/Yin_U001.md#nuc18-u001) on reversing module sides.
For finite index the section \(w\mapsto [H:H_0]^{-1}\sum_{hH_0} h\otimes h^{-1}w\) is well defined by balancing and equivariant by reindexing.

[Schur's lemma in an abelian category](../../literature/pdf/EGNO15--author.pdf#page=22), Lemma 1.5.2, gives the division endomorphism ring and the vanishing between different simple types.
The [intrinsic spaces of C435](../../claims/Yin_C_A0435_v1.md#reduction-and-uniqueness) with [R377](Yin_R_A0377_v1.md#intrinsic-edges) apply on the finite-basis Cayley tree after reversing sides by \(g\mapsto g^{-1}\).
On a nonzero finite-dimensional vertex space, subtracting an eigenvalue makes the restriction singular, so the difference cannot be an invertible endomorphism.
Thus it is zero, even though \(W\) itself need not have finite complex dimension.
Finite generation of \(W\) bounds the number of translated coordinates in any one map, and commutation with \(z\) determines the other columns.
The resulting Laurent matrices act separately on multiplicity spaces, and tensor over the field preserves their cokernels.

I checked [Cohn, Corollary 1.4.4](../../literature/pdf/Coh06.pdf#page=103) and [Theorem 1.4.7 with the Euclidean reduction on pp. 80–81](../../literature/pdf/Coh06.pdf#page=104).
Clearing powers of the unit \(t\) reduces the finite matrix to the polynomial case and all diagonalizing operations remain invertible over \(P\).
The only nonunit linear factors have nonzero roots.
Taking successive factors allows repetitions and the empty torsion part.
One product of the nonzero relations kills the entire torsion part even for infinite-dimensional \(W\).
Replacing this product \(p(t)\) by \(p(t)p(t^{-1})\) gives a central element since \(H\) conjugates \(z\) to \(z^{\pm1}\).
It acts injectively on the free multiplicity terms, so its kernel is exactly \(M_0\), an object of \(\mathcal A_L\) by C665.
Averaging on \(M/M_0\) and exact induction give the asserted summand, with nonzero degree-zero extension when the quotient is nonzero by the unit injection.

For (3) it suffices by restriction, averaging and the finite filtration to treat one scalar \(\lambda\ne0\).
If \(z\) fixes a vertex, right multiplication by \(z-\lambda\) on the induced free resolution becomes a chain isomorphism over \(A_T\).
Its inverse belongs to the cyclic closure in that vertex and commutes with the coefficients from \(F\).
If \(z\) translates, the kernel of \(\chi\bmod m\) has finite index and \(f\mapsto f z^{-\chi(f)/m}\) identifies it with the subgroup in (2) fixing the axis pointwise inside \(F_1\times\langle z\rangle\).
The action of this element on the restricted coefficient is exactly \(\lambda^{-\chi(f)/m}\) times that of \(f\).
[C398, conclusion 4](../../claims/Yin_C_A0398_v1.md#conclusions) with [R340](Yin_R_A0340_v1.md#whole-finding) applies to a graph of trivial groups.
The character automorphism and its inverse transport every matrix factorization, preserving inner rank and hence full actual rank of the square differential.
Thus the twisted module has a finite free resolution inverted over \(D_{F_\chi}\) for every \(\lambda\in\mathbb C^\times\).
In this translation case both terms of the \(z-\lambda\) presentation vanish after induction and derived extension.
The Laurent description proves injectivity before taking its cone in both cases.

### The common category

Take \(X\) in the ordinary heart of \(\mathcal C_{A,B}\).
A component of its \(A\)-filtration has a two-term resolution by summands of finite sums of generators in one class, by [C665](../../claims/Yin_C_A0665_v1.md#projectives-and-finite-presentations) followed by exact induction.
After extension to \(A_B\) the terms have cohomology only in degree zero.
The kernel and cokernel in the exact abelian category \(\mathcal E_{A_B}\) give the cohomology in degrees \(-1,0\).
The cohomology sequences of the filtration take place in the same category by closure under kernels, cokernels and extensions.
I checked [Etingof, Gelaki, Nikshych and Ostrik, Theorem 1.5.4 and (1.6), p. 5](../../literature/pdf/EGNO15--author.pdf#page=22) for uniqueness and additivity of the simple multiplicities in this length category.
Breaking the exact sequences at their images gives additivity of the multiplicity in degree zero minus that in degree \(-1\).
The total vanishes since \(X\) is killed by derived extension to \(A_B\).
Every support here acts freely on \(B\), so C667 separates the classes and the total vanishes for each class separately.

For \([H:L]<\infty\), restriction of the finite cover to \(L\) gives a finite sum of selected simples and the quotient retains this property by C665.
Averaging therefore puts the component itself in the additive closure under summands of these generators.
Its contribution is nonnegative, with a positive entry for a nonzero component.
Hence every such factor is zero, and C665 (6) followed by the filtration gives (a).
For a line class use a single representative \(L\) throughout.
By (3) the contribution comes entirely from the quotient by \(M_0\), again nonnegative with a positive entry for a nonzero quotient.
Thus every such factor has \(M=M_0\) and vanishes on extension to every tree.

No sign claim is needed for the remaining classes.
The cyclic supports either fix a vertex or act freely, since a translation retains positive length under nonzero powers.
The branching supports have this same dichotomy by C668.
For any tree \(T\), the elliptic terms vanish and the free terms give the only possible constituents in each cohomology module of the derived extension.
Applying this argument from the \(A\)- and \(B\)-filtrations gives disjoint lists by C667 (34), since each opposite intersection is trivial and the supports are infinite.
Finite length therefore forces every cohomology module to vanish.
The perfect module \(X\) is finitely presented, so [C669 (15)](../../claims/Yin_C_A0669_v1.md#arbitrary-acyclic-modules) puts it in \(\mathcal F_T\).
Bounded ordinary truncations and interchange of the pairs give (5).

### Maps in the quotient

I checked [C669 v1](../../claims/Yin_C_A0669_v1.md#argument) at Git blob `f74765e77200e27bf7ddd9853f8e6676006b0b0e` and subsequently checked [R620](Yin_R_A0620_v1.md#finding) on this same input.
Only its single-pair hypotheses 1 and 3 are needed for (14)–(22).
In (15) the cone attachments make the cohomology of the union local since each map from a finite cone factors through a stage and dies at the next.
Modulo the original module the finite sets closed under attaching differentials give a filtered union of finite objects of the thick category.
Ordinary truncations on the individual tree and the finite-width resolution of the localization therefore give acyclic cohomology of this quotient, with the stated filtered presentations.
Below degree \(-1\) the cohomology of the union is both local and acyclic, giving the Tor bound.
For an acyclic module the connecting isomorphism recovers it from degree \(-1\) of the quotient, so finite presentation splits it off a finite heart object.

For C669 (18) the product embedding of (14) and heredity of \(A_B\) give
\[
  \operatorname{Tor}_1^R(A_A,U)
       =\operatorname{Tor}_1^{A_B}(A_A A_B,U)
       \hookrightarrow\operatorname{Tor}_1^{A_B}(D_K,U)=0,
       \qquad U=A_B\otimes_R Z ,
\]
since \(Z\) is \(A_A\)-acyclic and has zero first Tor with \(A_B\).
The image of the unit then has zero tensor and first Tor with \(A_A\), and the kernel lies in both acyclic categories.
Perfection in (19) uses the component filtration and the vanishing into the opposite fraction module in (16), obtained by the dual unit injection.
These give finite coordinate support for first Ext into free sums, while second Ext is a quotient of the corresponding group for the ambient perfect object since the global dimension is at most two.
The filtration by degrees of the enlarged resolution thus makes the derived summand factor through a finite free subcomplex.
This step supplies an actual object in the common thick category.
For the lifting in (21), (17) and (20) ensure that finitely many generating images modulo the target lie in a perfect common acyclic submodule.
In (17) the \(A_A\)-acyclic submodule of a single generator whose support has infinite index in its commensurator is a summand of a possibly infinite sum of generators.
A finite generating set after extension detects all necessary coordinates by the unit injections.
The hereditary finiteness argument extends this to the successive quotients.
This justifies the use of (21) for the full single-pair Hom, including surjectivity.

I checked the quotient description in [Blumberg, Gepner and Tabuada, arXiv v4, Proposition 5.14](../../literature/pdf/BGT13--arxiv-v4.pdf#page=35) at \(\kappa=\omega\), [Stacks, Lemma 13.6.6 and Definition 13.6.7](../../literature/pdf/The26b/05RA--20261215.html#05RG) and the construction before [Lemma 4.27.2](../../literature/pdf/The26b/04VB--20261215.html#04VD).
For a roof to \(Y[i]\), \(Y\in\mathcal P_A\), the negative cohomology of its unshifted middle object agrees with that of the denominator cone since the connecting map to \(Y\) vanishes by the unit injection into the extension to \(A_B\).
The negative truncation is in \(\mathcal C\), and the shifted nonnegative truncation receives no nonzero map from an ordinary module for \(i<0\).
In degree zero both arrows factor through \(Z\) in (22).
Here \(Z\in\mathcal F_A\) by extensions and its first Tor with \(A_B\) vanishes by the short exact sequence.
Thus (18)–(19) apply.
Any numerator killed by extension to \(A_B\) factors through this common kernel by naturality of the unit.
These arguments allow any source generator on the list.

For a source whose support has finite index in its commensurator, (5) permits using (a) for the source pair, so the numerator factors through \(Y\).
The [double coset test of C656](../../claims/Yin_C_A0656_v1.md#which-double-cosets-can-contribute) then gives the required vanishing.
For the cyclic and branching sources of infinite index the extension to the localization paired with the target is zero or is semisimple with no common simple constituent for distinct classes.
For a line source first use \(X=\operatorname{Ind}_F^K W\) with the source pair as in (6).
Right multiplication by \(p(z)\) is balanced over \(P_F\) and injective by first inducing to \(H_0\).
Its perfect cokernel is killed over every tree by the scalar cases of (3), including the zero cokernel for a unit.
Thus \(\rho_p\) becomes invertible.
In a map into a common heart object the composite to the last filtration factor is zero off the source class by C665 (6).
On the source class it comes from an \(H\)-map \(b\), and \(b(hp(z)\otimes w)=hp(z)b(1\otimes w)=0\) for the annihilator of that factor.
Multiplication of the finitely many polynomials is nonzero and kills the composite into the common heart object.
Applying this to \(\pi f\) makes \(f\rho_p\) factor through \(Y\), hence vanish for distinct classes by C656.
Inverting \(\rho_p\) and using the finite-index section gives (7).

For a single class one can conjugate the supports and intersect each with the first.
Finite-index restriction, induction and averaging reduce every finite sum to a retract of a sum for one tree.
The comparison by extension to the paired ring is injective as above and surjective by the single-pair lifts, which remain roofs in the larger category by (5).
It preserves compositions.
Semisimplicity gives a reverse by splitting the kernel and image and inverting on a complement of the kernel.
Extension by zero and compression preserve \(fgf=f\) for retracts, and the zero Hom between classes permits taking the direct sum of these reverses.

### Descent, projective classes and traces

The normal core retains the pair bound, and conjugation permutes its transported pairs up to equivariant isomorphism.
Independence of the finite-index choices and (5) give invariance of \(\mathcal T\) and \(\mathcal C\).
These are the invariances needed in the [descent argument of C669](../../claims/Yin_C_A0669_v1.md#passage-to-the-overgroup).
Restriction of an induction is the finite sum of its transports, so both adjoints preserve the categories being quotiented out.
The unit, counit and averaging section descend by naturality.
An ordinary truncation of an object restricting into \(\mathcal C\) is a summand of the induction of its restricted truncation, giving the bounded structure on \(\mathcal C_G\).
Adjunction gives negative Hom vanishing for the induced generators in the quotient.
For a reverse \(b_0\) of the restricted map, naturality gives
\[
 f\epsilon_X\operatorname{Ind}(b_0)\sigma_Y f
 =\epsilon_Y\operatorname{Ind}\big((\operatorname{Res} f)b_0(\operatorname{Res} f)\big)\sigma_X=f .
\]
In sorting the shifts the only possible nonzero boundary for \(j<0\le i\) has \(j=-1,\ i=0\).
The two idempotents of the boundary and its reverse split off an isomorphism, leaving a split extension in the required order.
For a resulting triangle \(P\to E\to N\to P[1]\) the vanishings of Hom from \(P\) and \(P[1]\) to \(N\) give the unique compatible endomorphisms on the ends.
Splitting an idempotent and taking the sum of the cones gives the triangle for a retract.
Finite shift ranges prove boundedness.

I checked [Burklund and Levy, arXiv v1, Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) with pp. 4 and 8 for the two identity functors, exact, generating and fully faithful on the hearts of these small idempotent-complete stable categories.
Both first negative groups vanish.
[BGT13, Propositions 5.13–5.15](../../literature/pdf/BGT13--arxiv-v4.pdf#page=35), [Definition 8.1 and pp. 52–53](../../literature/pdf/BGT13--arxiv-v4.pdf#page=52) and [Theorem 9.8](../../literature/pdf/BGT13--arxiv-v4.pdf#page=58) give the localization sequence for the completed quotient, so \(K_{-1}(\mathcal T_G)=0\).
In [C424 (2)](../../claims/Yin_C_A0424_v1.md#a-localization-observation) with [R366](Yin_R_A0366_v1.md#formal-vertex-localization), the opposite endomorphism ring of the quotient generator receives the formal localization, and scalar extension back splits the induced map on projective classes.
The cokernel injection therefore gives surjectivity to the formal localization.
The transported list contains a complete pair and its combined vertex classes are invariant.
[C666](../../claims/Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) thus supplies the actual invariant ring in [C664 (12)](../../claims/Yin_C_A0664_v1.md#finite-extensions-and-the-remaining-projective-map) with [R615](Yin_R_A0615_v1.md#finding).
Finite averaging preserves heredity for its crossed product, and the final universal localization gives the surjection onto \(K_0(D_G)\).

I checked [two-tree assembly in C640](../../claims/Yin_C_A0640_v1.md#two-tree-assembly) with [R590](Yin_R_A0590_v1.md#ordinary-induction-assembly-and-trace).
The connected subcomplexes with finitely many cell orbits for a finitely generated subgroup have finite valence and bipartite flag links.
Their path groups act properly and cocompactly on the finite-dimensional CAT(0) covers.
Every kernel loop dies after adjoining a product of two finite subtrees.
[Wegner, arXiv v3, Examples 2.14 and 2.16 and Proposition 2.17](../../literature/pdf/Weg15--arxiv-v3.pdf#page=5) allow arbitrary transition homomorphisms and finite-index overgroups for assembly with finite wreath products.
The ordinary complex group-ring specialization meets [Bartels, Lück and Reich, Theorem 1.5(i)](../../literature/pdf/BLR08.pdf#page=4) since \(\mathbb C\) is regular and all finite orders are units.
The [orbit convention correction for (4.1)](../literature/BLR08/Yin_U001.md#finite-orbit-category) leaves the subgroup inclusion maps unchanged.
The direct sum surjects onto the colimit, giving the first projective surjection.

Finite subgroup orders in \(G\) are bounded by the subgroup bound times the index.
For [Knebusch, Linnell and Schick, Theorem 3.7](../../literature/pdf/KLS17.pdf#page=12) I checked the projective implication with semisimplicity retained, using [the direct verification](../literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis).
The kernel over \(D_G\) is split and extends to the affiliated kernel for every rectangular matrix.
Projective modules over each finite subgroup algebra split into ideals of scalar minimal projections, giving exactly the permitted center-valued span in [Definition 1.2](../../literature/pdf/KLS17.pdf#page=3).
No passage through arbitrary finitely generated modules is needed.
Scalar traces of those classes are integral multiples of the reciprocal subgroup orders.
Each reciprocal occurs as the trace of the kernel of the complement of the averaging projection.
Their additive span is \(\ell(G)^{-1}\mathbb Z\), giving equality for \(d(G)\).
In the torsion-free case faithfulness leaves only zero and the identity as scalar projections in \(D_G\).
Every nonzero element then has both supports equal to the identity and its relative inverse is a two-sided inverse.

### Source coverage and limits

I recovered the candidate hashes in the respective independent reviews of C640, C656, C657 and C664–C669 by restoring the initial selections and omitting the later decisions in memory.
For C655 this did not reproduce the hash in [R605](Yin_R_A0605_v1.md#finding).
I compared its findings with the [current C655 v1](../../claims/Yin_C_A0655_v1.md#statement) at Git blob `24538b9ac507faad6fa8df07a9b32f96b7d11cb9` and checked the needed arguments directly.
The reduced finite free resolution has equal ranks by the two vanishings.
Strict expansion for a simple gives the normalized incidences, and the sums of irreducible reducing families on each support are preserved by transport.
Simplicity forces one orbit of supports, with a finitely generated stabilizer acting cocompactly on a chosen support.
A nonzero intertwining component with a further induction from an infinite-index subgroup would cover the same support by finitely many orbits of that subgroup, contradicting freeness.
For a vector in the kernel of the restriction test one takes a finite coordinate subpresentation containing its lifted relation.
The unit kernel of that cokernel belongs to the smaller length category by heredity and the finite presentation argument.
Adjunction kills its map into the restriction by that same Hom test.
This gives the two tests for one inducing simple, in agreement with the rechecks in R618 and R620.

I found the source coverage adequate at the scopes recorded here.
I accept the stated external inputs at statement and applicability depth, using the cited inspections for unchanged foundations.
I did not re-audit the complete external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C670 v1 statement](../../claims/Yin_C_A0670_v1.md#statement) | All group, tree, pair and matrix quantifiers, both projective surjections, closures, trace statements, torsion-free case, common category and generator comparison. |
| [Finding](#finding) | [C670 v1 argument](../../claims/Yin_C_A0670_v1.md#argument) | Whole proof including (3)–(7), the unit on the entire induced module, the character twist, both filtrations, roofs and reverse maps, descent, both bounded structures, localization, assembly and traces. |
| [Finding](#finding) | [C668 v1](../../claims/Yin_C_A0668_v1.md#the-two-possibilities-for-a-commensurator) | Branching alternative, line, normal factors and (1)–(2) for arbitrary other pairs. |
| [Finding](#finding) | [C665 v1](../../claims/Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) | Both tests, finite-index operations, projective presentations, comparison (6) and ordinary hearts for individual trees. |
| [Finding](#finding) | [C666 v1](../../claims/Yin_C_A0666_v1.md#statement) | Embedded initial spaces in the faithful flatness proof, products, simultaneous localization and combined vertex classes at arbitrary valence. |
| [Finding](#finding) | [C667 v1](../../claims/Yin_C_A0667_v1.md#statement) | Length, splitting (23) and disjointness by (34) for free actions. |
| [Finding](#finding) | [C669 v1](../../claims/Yin_C_A0669_v1.md#statement) | Single-pair hypotheses 1 and 3, (14)–(22), perfect common subobjects, comparison and the descent argument with invariant categories. |
| [Finding](#finding) | [C435 v1](../../claims/Yin_C_A0435_v1.md#reduction-and-uniqueness) | Intrinsic finite vertex spaces, functoriality and the resolution under reversal of module sides. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#conclusions) | Conclusion 4 with trivial stabilizers for character twists. |
| [Finding](#finding) | [C655 v1](../../claims/Yin_C_A0655_v1.md#the-free-group-inputs) | Free group category, finite free resolutions and the two tests for the inducing simple. |
| [Finding](#finding) | [C656 v1](../../claims/Yin_C_A0656_v1.md#which-double-cosets-can-contribute) | Generation and vanishing between distinct classes before localization. |
| [Finding](#finding) | [C657 v1](../../claims/Yin_C_A0657_v1.md#vertex-and-graph-localizations) | Inversion lists for arbitrary finite-index free subgroup choices. |
| [Finding](#finding) | [C424 v1](../../claims/Yin_C_A0424_v1.md#a-localization-observation) | Nonconnective localization sequence, injection of the cokernel and hereditary consequence. |
| [Finding](#finding) | [C664 v1](../../claims/Yin_C_A0664_v1.md#finite-extensions-and-the-remaining-projective-map) | Crossed product, heredity and last surjection in (12) under the hypothesis of C666. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimple actual closures, finite index, subgroup inclusions and projection traces. |
| [Finding](#finding) | [C640 v1](../../claims/Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator) | Free subgroups at vertices, global dimension, assembly for arbitrary pairs and overgroups, ordinary induction and the two trace conclusions. |
| [Finding](#finding) | [EGNO15, p. 5](../../literature/pdf/EGNO15--author.pdf#page=22) | Lemma 1.5.2, Theorem 1.5.4 and (1.6) for the exact length categories. |
| [Finding](#finding) | [Cohn, pp. 79–81](../../literature/pdf/Coh06.pdf#page=104) | Corollary 1.4.4 and Theorem 1.4.7 for finite presentations over the Laurent ring. |
