---
author: Yin
---

# Independent review of full ranks for central locally finite extensions

## Finding

At 2026-12-15T21:09 UTC I independently reviewed for Yin the entire [C687 v1 candidate](../../claims/Yin_C_A0687_v1.md#decision-initial) at Git blob `2357619db35392800e5eb81e3251d0d4bf31124f`.
I worked in a separate agent context and took no part in development.
I formed my initial findings from the fixed text, the applicable rules, the relevant portions of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract), the mathematical inputs and original sources before reading earlier review conclusions and completing the attribution checks below.
No development dialogue, drafts, strategy discussions or author defenses entered my initial assessment.
After that assessment I received a reference for finite normal generation and a possible example for the introduction.
I checked the introduction using the published construction below.

**Both assertions hold.**
The first applies to every eligible rank family at the prescribed prime and all finite square sizes.
For the second, rational evaluation supplies a particular eligible family for each prime on either specified \(U\).
The result gives sufficient conditions for the single-group implications in A0008 v2 under the summed regular trace and omitted-zero determinant convention.
It leaves the unrestricted implications, product permanence and converses undecided.
I made no Task completion assessment.

### The rank on the quotient

The columns of \(C_{m,i}\) generate \((N^i)^m\) as a right module by centrality.
Thus changing a lift in (1) adds to the first block a combination of the second, and specializing a zero block to a zero lift is legitimate.
Restriction to the second block gives nonnegativity.
Grouping columns by diagonal blocks in a direct sum or upper triangular matrix gives the corresponding rank axiom after subtracting the additive term \(r(C_{m,i+1})\).
In a product, \(Y\) carries the \(i\)-th power into the \(i\)-th power, giving the bound by \(g_i(\bar X)\).
For the other bound, subtracting \(X\) times the second row in the displayed block matrix clears the last two upper blocks.
Alternatively the first columns clear just the middle upper block.
Putting the lower rows and the middle columns first then gives a triangular matrix with diagonal blocks \(C_{n,i+1}\) and \([C_{m,i+1}\ X Y C_{h,i}]\).
Comparison gives the bound by \(g_i(\bar Y)\).

For the common column block \(W\), adding the second block row to the first leaves diagonal blocks \([U_1\ U_2]\) and \(-W\) in a lower triangular matrix.
Here \(X C_{n,i+1}\) factors through \(X C_{n,i}\) by multiplication of generators and through \(C_{m,i+1}\) by centrality.
Consequently the sum of (1) is bounded by the telescoping difference \(r(X)-r(X C_{n,b})=r(X)\).
For full square \(X\), multiplication by \(X\) preserves the rank of \(C_{m,i}\) by the lower product inequality.
Restriction to that first block gives the reverse bound after summation, including normalization at the identity.
This proves (2) also for \(N=0\), when a zero generator suffices.
For comparison, on a finite \(p\)-group \(F\) the normalized regular matrix rank gives the first layer weight \(1/|F|\), since the augmentation ideal has codimension one.
The sum avoids any dependence on a lower bound for this weight.

### Two specializations

For each finite \(F\le P\), extending the nilpotent augmentation ideal of \(kF\) to \(kL\) preserves nilpotence by centrality.
The closures of tails of the pulled-back ranks have the finite intersection property in the compact product of matrix coordinate intervals.
Each equality of two finite matrices modulo \(P\) holds on a tail, since only finitely many label differences are needed.
The limit therefore descends, retains every full square value and has value at most the fixed \(\rho(X)<n\) on the chosen matrix.
If \(Xy\) vanishes modulo some \(F\), multiplying by \(\sum_{f\in F}f\) replaces the coefficients by their coset sums at every label.
A column nonzero modulo \(P\) is nonzero modulo \(F\), so this gives a nonzero kernel column before specialization.
There is no division by \(|F|\).

For \(F\le B\) finite, the distinct irreducible factors for cyclic groups of order prime to \(p\) yield the stated product of fields.
The orthogonal central idempotents give mutually inverse factorizations on the corresponding summands.
A zero weight contributes zero on every matrix, and positive weights sum to one.
Thus a component of normalized value at most \(r(\bar X)\) exists and each positive component preserves every full square value.
On a fixed smaller subgroup algebra any later field projection takes each element either to zero or to a unit in the chosen field.
The resulting zero-or-one condition survives the second limit.
Exactly one primitive component of each finite subgroup algebra survives, and any nonzero residue has its inverse already in such a component.
This proves the field assertion for \(K\).
Every multiple of an element of \(\mathfrak m\) has rank zero by the product bound.
By subadditivity this holds for every matrix over the extended ideal, so adding such a matrix preserves rank in both directions.
Thus \(r'\) descends through that ideal.
The decomposition over a transversal of \(Q\) is free over \(kB\), so specializing the coefficients retains a basis and takes every twisting unit to a unit.
For a putative nonzero kernel column after specialization, a single finite subgroup contains the supports of the lifted coefficients of the column and its product.
Its surviving idempotent kills every product coefficient and preserves a nonzero column coefficient.
Centrality contradicts injectivity on \(L/P\).
Both arguments include the case of a trivial primary part.

### Full values in class at most two

The image of \(M\) is finitely generated of class at most two.
In the proposed group with central basic commutators, both the derived subgroup and the abelianization are finitely generated abelian.
Lifts of generators of the projected kernel together with generators of its intersection with the derived subgroup generate the whole kernel.
This yields the required finite presentation, with redundant generators allowed.
Evaluating the relators in \(M\) normally generates \(M\cap T\).
Centrality turns this into ordinary finite generation, and local finiteness makes the kernel finite.
Every finite subgroup of \(M\) is contained in this kernel since \(Q\) is torsion-free.

In \(k[M/(M\cap P)]\) the surviving field component of \(kD\) embeds in \(K\).
Distinct degrees of the image of \(M\) stay distinct in \(Q\).
Thus \(e a\) is nonzero in the chosen component by \(v\ne0\), and the other components of \(e a+1-e\) are identities.
The central filtration in C683 gives regularity of each lift in \(kM\) and its class two estimate gives full first rank for the original family.
Both specializations preserve this value, and the second sends \(e a+1-e\) to \(v\) since it sends \(e\) to one.
This proves the scalar hypothesis for every subgroup of class at most two, regardless of the size of \(T\).

### Weighted isolation and the cyclic step

For \(N\triangleleft L\) in the induction, conjugation by a homogeneous unit preserves \(K^\sigma N\) and its division ring.
A common left denominator reduces independence of the coset units over \(D_N\) to disjoint supports over \(K^\sigma N\).
In particular clearing \(x s^{-1}\) gives the left Ore equation in \(K^\sigma L\) for the nonzero denominators from \(K^\sigma N\).
All have rank one by induction.
The common denominator proof in C680 therefore works with the twist, including the product check by clearing \(Y\) and then \(X s^{-1}\).
For finite quotient the localized domain is a division ring by injectivity of right multiplication on a finite-dimensional left vector space.
For infinite cyclic quotient the powers of one homogeneous lift supply a Laurent basis, since a unit from the identity component can be absorbed into each coefficient.
The group \(C\) is normal and \(N\cap C\) is central in \(C\) by C646.
The embedding of \(C/(N\cap C)\) in the cyclic quotient gives class at most two.

Conjugation on a fixed homogeneous line defines a character on the subgroup fixing its degree because the scalar twisting factors cancel in successive conjugations.
The subtraction killing a nontrivial character preserves \(a=bz\) and multiplies the identity coefficient of \(b\) by \(1-\lambda(t)\ne0\).
No outside degree enters \(C\), and the original degrees there cannot proliferate.
Thus the process terminates with \(b_0\ne0\).
When the first coset is the only one, (3) follows at once.
Otherwise \(N_3\) has finite index in \(N\) and all \(\beta_i(t)\) lie in \(N_2\) for \(t\in N_3\).
Moving \(u_t\) to the left across \(u_{g_i}u_c\) gives precisely the scalar \(\lambda_c(t)\) and the multiplier \(A_i(t)\) of (4).
The scalar relating \(u_{g_i c}\) to \(u_{g_i}u_c\) cancels.

Independence of the distinct characters implies their evaluation vectors span \(K^{m_i}\), since any annihilator would be a relation.
Left translation rescales the rows by nonzero scalars.
Equality of the relative labels for \(t,t'\) gives \(\beta_i(t t'^{-1})=\beta_j(t t'^{-1})\).
The equalizer in \(N_3\) has infinite index because \(g_j^{-1}g_i\notin C\).
For each fixed list entry, avoiding each previously used relative label thus excludes at most one right coset for the left translating element.
The finite coset avoidance argument of C646 provides all the lists before the Følner set is chosen.

For an interior point \(x\) in part \(i\), \(y=x\beta_i(t)^{-1}\) puts the other entries at \(x\beta_i(t)^{-1}\beta_j(t)\) in parts \(j\ne i\).
The columns restrict at \((i,x)\) to the basis vectors just chosen up to nonzero scalars.
Different lists for this point use disjoint sets of other positions, so their success events are independent, even when positions repeat within one list.
Each success probability is at least \(\epsilon^{(s-1)\max_i m_i}\).
Weighting each position by its number of scalar coordinates gives the stated expectation by linearity, with at most \(\delta M|D|\) boundary cost.
Choosing \(\epsilon+\delta<1/M\) and then \(r\) large gives fewer than \(|D|\) marked scalar coordinates for some outcome.
A vector orthogonal to the columns and vanishing on those coordinates vanishes at every other position by the basis property and the use of the original marks.
The column span therefore has dimension greater than \((M-1)|D|\) over \(K\).
Since \(m_1=1\), projection off the first part has nonzero kernel on that span.
This argument works in finite characteristic with the ordinary nondegenerate bilinear pairing.

The same combination on \(a,b\) gives \(w a_0=w b_0 z\), since \(z\) commutes with the right multipliers.
Cancel the nonzero \(w\) in \(D_N\) inside \(D_L\).
Then \(a_0=b_0z\ne0\), and the class two hypothesis and the product bound force rank one for \(z\).
Clearing central denominators and eliminating over the fraction field gives equality with the division ring rank on all central matrices.
The skew Laurent classification below gives equality throughout the intermediate ring.
The hierarchy of C646, successive cyclic steps for finitely generated abelian quotients and finite support at directed unions prove scalar fullness throughout \(Q\).
The denominator rule and elimination over \(D_Q\) give the full matrix assertion.

### Injectivity and the evaluation implication

A nonzero kernel column over \(D_Q\) would give one over the specialized algebra by a common right denominator.
Thus the specialized square matrix has division ring rank \(n\), contradicting the retained strict bound.
For finite index, the coset basis is on the right over \(kH_0\), so the expanded matrix is injective and \(X V=V X_0\).
The row matrix \(V\) has rank \(n\) by its right inverse, and right multiplication by the full \(an\)-square \(X_0\) preserves this rank.
This proves fullness over \(kH\) without normality of \(H_0\).
Restriction of scalars from a finite coefficient field extension likewise preserves the kernel test, multiplying the size by the field degree.

For finitely generated \(H\le C_U^{\rm f}(R)\) let \(R_0\) be the common finite-index subgroup of \(R\) fixed pointwise by its generators.
The kernel of the action on \(R/R_0\) has finite index and is finitely generated.
For each coset representative \(t\), the map \(h\mapsto t^{-1}hth^{-1}\) from this kernel into \(R_0\) is a homomorphism because the kernel fixes \(R_0\) pointwise.
Its image is finite by local finiteness.
Intersecting finitely many kernels proves the claimed finite action, using just the indicated argument of C684.
Its kernel \(H_0\) contains \(H\cap R\) by abelianness, centralizes it and maps modulo it into \(U/R\).

The first assertion now supplies exactly the interim hypothesis of C686, also for the finite-index stabilizer \(H'\) there.
In the subsequent calculation finite action and finite commutator images allow the finite invariant \(F\) containing the prescribed preimages even for infinite \(H\cap R\).
The surviving prime-to-\(p\) component has central coefficient algebra because each commutator on that part already occurs on its finite subgroup.
The nonzero normalized coefficient and a putative kernel coefficient survive together in a field specialization as in C686.
The twisted domain argument applies since \(H'/(H\cap R)\) embeds in \(U/R\).
Lifting injectivity across the locally finite \(p\)-part and expanding the residue field give the full rank multiplier in the test at precision \(j-1\).
The subgroup pullback of that test and vanishing at every height for the chosen family yield C686 (6).
These steps use no further finite presentation assumption.

For each \(p\), the overring construction and the translated restrictions in C686 give both vanishing and the exponential support bound on the same family.
At \(j\ge l+D(l)+1\) averaging on the prime-to-\(p\) part costs zero valuation, and the remaining character cost \(D(l)\) is uniform in \(F\).
This recovers valuation at least \(l\) for each translated identity coefficient, for arbitrary \(l\).
The opposite zero implication, pivot invertibility and the stable finiteness implication are unchanged.
Thus \(\mathrm{EF}_p(G)\) holds for each prime and \(\mathrm{SF}_+(G)\) follows.

### Reused findings and source completeness

Restoring each initial selector and excluding later decisions in memory reproduced all seven candidate Git blobs identified by the independent findings linked in the bindings below.
I checked their relationships and bindings and reused the unchanged arguments only at the indicated scopes.
The two new rank passages, weighted isolation and replacement of the presentation hypothesis are checked here.

I checked and accept [KLM88, Lemma 4.1(i)–(ii), pp. 679–680](../../literature/pdf/KLM88.pdf#page=5) in the publisher original with the conventions on pp. 675–676.
Take both groups equal to the torsion-free elementary amenable subgroup and the coefficient ring equal to the field.
The homogeneous units meet the crossed product convention, the index is one and all finite subgroups are trivial.
Only the trivial subgroup contributes to the induction map, and the class of the one-dimensional space generates \(G_0(K)\) and induces the regular module of the simple Artinian quotient.
Surjectivity on \(G_0\) forces matrix size one by the multiplicity of the simple right module, giving an embedding in a division ring.
This verifies the [recorded specialization](../literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors).
Amenability and this domain property give both Ore conditions by [Tamari's theorem in Lin06, arXiv v2, Theorem 2.6, p. 4](../../literature/pdf/Lin06--arxiv-v2.pdf#page=4).

I checked [JL20, arXiv v1, pp. 3 and 6](../../literature/pdf/JL20--arxiv-v1.pdf#page=3) for the rectangular rank convention and localization (1), and [Proposition 1.6, p. 8](../../literature/pdf/JL20--arxiv-v1.pdf#page=8) for the finite product weights by iteration.
For a division ring and its automorphism as on pp. 18–19, I accept [Corollary 5.2, p. 20](../../literature/pdf/JL20--arxiv-v1.pdf#page=20) for infinite inner order and [Theorem 5.8, pp. 24–25](../../literature/pdf/JL20--arxiv-v1.pdf#page=24) for finite inner order.
The former gives uniqueness and the latter gives injectivity of restriction to the center.
These checks concern the statements and applicability of the external inputs without a new full proof audit of those works.

For the local presentation argument I checked [Rob96, 5.2.18, p. 137](../../literature/pdf/Rob96.pdf#page=154) and [2.2.3–4, pp. 53–54](../../literature/pdf/Rob96.pdf#page=70) in the second edition.
A finitely generated nilpotent group has a finite series with cyclic factors, giving finite presentation by successive extensions.
For the finitely generated source \(M\) with finitely presented image, [14.1.3, p. 418](../../literature/pdf/Rob96.pdf#page=435) is P. Hall's finite normal generation lemma.
For the introductory example take \(A=\bigoplus_{i\ge1}\mathbb Z/p\mathbb Z\) in [the proof of P. Hall's theorem 14.1.1, p. 417](../../literature/pdf/Rob96.pdf#page=434).
There \(H/M\) has two generators and center \(X'/M\cong A\), and its quotient by that center is \(\mathbb Z\wr\mathbb Z\).
This quotient is torsion-free and elementary amenable as an extension of a free abelian group by \(\mathbb Z\), so the torsion elements are precisely the infinite central subgroup.
The quotient is not finitely presented by [14.1.4, p. 419](../../literature/pdf/Rob96.pdf#page=436).

For the character argument proved locally I checked [The26b, Stacks Project, Lemma 9.13.1, tag 0CKL](https://stacks.math.columbia.edu/tag/0CKL) on 15 December 2026 UTC.
The distinct homomorphisms \(N_3\to K^\times\) qualify as monoid homomorphisms into \(K\) under multiplication, with no restriction on the characteristic or commutativity of \(N_3\).
I found no unresolved mathematical dependency or source identification issue at the uses checked and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C687 v1 statement](../../claims/Yin_C_A0687_v1.md#statement) | Both assertions, all rank, matrix, field and group quantifiers, finite index, choices of subgroup and hypotheses on the kernel and quotient. |
| [Finding](#finding) | [C687 v1 argument](../../claims/Yin_C_A0687_v1.md#argument) | Whole proof including (1)–(4), two limits, class two lifts, weighted isolation, localization, finite index and the evaluation argument without the presentation assumption. |
| [Finding](#finding) | [C687 v1 scope](../../claims/Yin_C_A0687_v1.md#scope-of-the-central-calculation) | Scalar weights over the specialization field, limits of rank compatibility and external source uses. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Original determinant, trace and evaluation conventions and scope of the single-group implications only. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#statement) | One-prime hypotheses (1)–(2) as in [R614](Yin_R_A0614_v1.md#finding). |
| [Finding](#finding) | [C663 v1 limits](../../claims/Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks) | Compactness of bounded rank coordinates and closed conditions on tails. |
| [Finding](#finding) | [C660 v1](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence for finite primary groups in the indicated characteristic as in [R611](Yin_R_A0611_v1.md#finding). |
| [Finding](#finding) | [C683 v1](../../claims/Yin_C_A0683_v1.md#regular-elements-in-the-class-two-calculation) | Regular lifts through finite central torsion and their full first rank as in [R634](Yin_R_A0634_v1.md#finding). |
| [Finding](#finding) | [C683 v1 quotient](../../claims/Yin_C_A0683_v1.md#a-rank-modulo-central-nilpotents) | Comparison with the first layer alone. |
| [Finding](#finding) | [C680 v1](../../claims/Yin_C_A0680_v1.md#extension-to-a-cyclic-quotient) | Denominator rule and group induction from [R631](Yin_R_A0631_v1.md#finding), with scalar twists checked here. |
| [Finding](#finding) | [C680 v1 fields](../../claims/Yin_C_A0680_v1.md#a-single-left-character-sum) | Finite abelian subgroup algebra split into field factors at orders prime to the characteristic. |
| [Finding](#finding) | [C646 v1](../../claims/Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) | Infinite-index equalizers, finite coset avoidance and the unweighted comparison as in [R597](Yin_R_A0597_v1.md#finding). |
| [Finding](#finding) | [C646 v1 groups](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Hierarchy, amenability, normality and centrality of the intersection. |
| [Finding](#finding) | [KLM88](../literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors) | Lemma 4.1(i)–(ii) for the torsion-free group, field coefficients and homogeneous units. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 on classical division ring fractions of amenable crossed product domains. |
| [Finding](#finding) | [JL20](../../literature/pdf/JL20--arxiv-v1.pdf#page=20) | Matrix rank convention, (1), finite product weights and Corollary 5.2 for infinite inner order. |
| [Finding](#finding) | [JL20 finite inner order](../../literature/pdf/JL20--arxiv-v1.pdf#page=24) | Theorem 5.8 on restriction to the center of the skew Laurent ring. |
| [Finding](#finding) | [C684 v1](../../claims/Yin_C_A0684_v1.md#finite-orbits-after-the-restrictions) | Finite action argument from [R635](Yin_R_A0635_v1.md#finding) applied to a common pointwise fixed subgroup of finite index. |
| [Finding](#finding) | [C686 v1](../../claims/Yin_C_A0686_v1.md#a-character-of-the-kernel-in-a-finitely-generated-subgroup) | Interim full rank hypothesis, finite action, character selection, residue injectivity and (6) as in [R637](Yin_R_A0637_v1.md#finding). |
| [Finding](#finding) | [C686 v1 test](../../claims/Yin_C_A0686_v1.md#finite-coefficients-and-a-test-at-a-prescribed-precision) | Obstruction (2)–(3) and pullback from the relative centralizer. |
| [Finding](#finding) | [C686 v1 evaluation](../../claims/Yin_C_A0686_v1.md#the-families-supplied-by-rational-evaluation) | Overring family, translated restrictions, vanishing and support bounds on both choices of subgroup. |
| [Finding](#finding) | [C686 v1 recovery](../../claims/Yin_C_A0686_v1.md#recovering-the-individual-coefficient) | Uniform character cost, recovery of each coefficient and evaluation consequences. |
| [Finding](#finding) | [Rob96](../../literature/pdf/Rob96.pdf#page=434) | The example in the proof of 14.1.1, failure of finite presentability in 14.1.4 and the presentation facts in 2.2.3–4, 5.2.18 and 14.1.3. |
