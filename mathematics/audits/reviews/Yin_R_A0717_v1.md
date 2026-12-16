---
author: Yin
---

# Independent review of the determinant levels and the label quotients in C765 v1

## Finding

At 2026-12-16T07:45 UTC I independently reviewed for Yin the [complete C765 v1 proposal](../../claims/Yin_C_A0765_v1.md#decision-initial) at Git blob `26a50d8aa4fda288248e68a3fa60138ba35fa635`.
I worked in a separate agent context and took no part in development or repair.
I formed my first findings from the fixed proposal, the relevant Task contracts, applicable rules, necessary upstream proofs and source passages before consulting independent findings on those inputs and completing the attribution checks.
I received no development discussion, working drafts, author defenses or prior verdict on C765.

The argument proves all five conclusions for every indicated prime power and the additional statements on the two augmentation filtrations.
For each determinant there is an infinite independent family in the rational abelianization of the free kernel that disappears in both tests (1) for every finite index subgroup containing the kernel.
The same family admits the finite characteristic tests (13)–(14).
The claim about compression requires just one suitable determinant and applies to its punctured group and central extension.

### Generic rank and counting

The unit top left entry determines the fourth coordinate from the other three by the determinant equation.
Thus each determinant has \(q^{3b}\) points and there are \(q^b\) levels.
For the product of \(n=2b\) independent formal factors before truncation, the top right coefficient in degree \(n\) is nonzero.
The ratio of the two first-row coefficients there determines the final slope, and the degree \(n\) equation after right multiplication by the inverse gives the last parameter since \(M_{n-1}N_{t_n}=M_n/c_n\ne0\).
This works through the last singleton factor.
The polynomial first row is coprime and has maximum degree \(n\), so the kernel of the \(2n\)-equation linear system for the other row consists of constant multiples of that first row with zero constant term, hence is zero.
It follows that the first-row coordinates generate the full rational function field in the \(2n\) parameters.
Differentiating the resulting rational inverse gives an inverse Jacobian even in positive characteristic.

The test matrix \(M_*\) has determinant one and meets the same coprimality and degree conditions.
It need only lie in the domain of the rational second-row solution.
The determinant differential forces the low coefficients of the fourth entry from the other three.
After factoring \(U^{b+1}\) from a variation in the truncation kernel, the multipliers \(1,-U^b,1+U^{2b}\) span the shifts by \(0,b,2b\) of polynomials of degree below \(b\).
They cover the full \(3b\)-dimensional range also in characteristic two.
The kernel dimension is \(b\), giving rank \(4b-b=3b\) and a nonzero polynomial minor after composition.

Each factor has parameter degree at most three, giving degree at most \(300\) per output and at most \(45000\) for the chosen minor.
The independent uniform inputs thus give the claimed exceptional mass by [Rote, Corollary Q2, p. 6](../../literature/pdf/Rot23--arxiv-v1.pdf#page=6).
For the remaining inputs fix the other \(50\) coordinates.
At each regular root the perturbation contributes only known coefficients at the next order since it has a factor \(v\).
The original Jacobian determines a lift with that constant term, as in [Bafna, Sudan, Velusamy and Xiang, Lemma 2.4, p. 4](../../literature/pdf/BSVX21--arxiv-v1.pdf#page=4) with \(s=1\).
Over \(k((v))\) eliminating powers of exponent \(301\) decreases total degree.
Evaluation on the distinct lifts has independent coordinates by interpolation, so at most \(301^{150}\) roots occur for each choice of the other variables.
Division by \(q^{200}\) after summing the \(q^{50}\) choices yields (4).
I also checked [Definition 1.1 and Corollary 1.3, p. 2](../../literature/pdf/BSVX21--arxiv-v1.pdf#page=2) for the sharper isolated-root comparison.

### Representations and the link operators

In a constituent of dimension below \(q\), a root character with highest nontrivial coefficient \(j\ge1+\epsilon\) would give \(q\) distinct weights.
On \(aU^{j-\epsilon}\) the difference between two diagonal conjugations in degree \(j\) is \(2(c-c')a\) for odd characteristic and \((c-c')^2a\) at two.
Both range over the field, and all higher terms are invisible to this character.
Using inverse diagonals treats the other root.
Consequently diagonals commute with the represented roots and act by scalars.
In the triangular refactorization each root parameter changes by a multiple of \(U^3\), already killed.
A highest nontrivial diagonal layer \(j\ge2\) now gives \(q\) upper weights by translating with \(y(cU^{j-1})\) and testing on \(x(aU)\).
The commutator evaluates the nontrivial additive character of that layer on \(ac\).
This excludes such a layer and makes the irreducible image abelian.

The triangular coordinates of \(a_t(c)\) give exactly the three first coefficients in odd characteristic and two further terms \(c^2t,c^2t^3\) at two, up to the signs already absorbed in the character parameters.
The triangular factors generate \(P\), so a nontrivial character has a nonzero parameter.
At two, applying \(\psi(y^2)=\psi(\gamma y)\) to the quadratic term uses the unique square root of \(Dt+Et^3\).
The average over \(c\) can survive only if the resulting linear coefficient vanishes.
Squaring that coefficient gives five distinct powers \(0,2,4,1,3\), hence at most four surviving slopes.

For the other constituents, averaging a rank-one projection under conjugation gives \(I/D\) by trace and irreducibility.
This is the matrix coefficient form of Schur orthogonality obtained from [Webb, Theorem 2.1.1, p. 14](../../literature/pdf/Web16--author.pdf#page=21) and [Lemmas 3.2.1–2, pp. 27–28](../../literature/pdf/Web16--author.pdf#page=34) on the complex endomorphism space.
The good measure has squared \(\ell^2\)-norm at most \(301^{150}/|P|\), giving \(301^{75}/\sqrt D\) after pairing with a coefficient.
Adding the exceptional mass gives less than \(2^{-300}\) since \(q\ge32\cdot1600^{200}>2^{2000}\).
The one-step average is a mean of subgroup projections, so the hundredth root gives norm below \(1/8\) off constants, also using \(4/q\) for nontrivial characters.

Right averaging is the point-to-line-to-point walk on each left coset of \(P\).
The fixed space consists of constants and every line meets points, proving connectedness within each determinant.
No line changes determinant.
The normalized incidence block therefore has a simple singular value one and all remaining singular values below \(1/\sqrt8\).
The two signs in the bipartite spectrum and the complete apex links follow.
At a marked point the missing tip pairs form a matching, and the first coordinate takes the line color just once per line.
This gives disjoint deleted edge sets and a matching in every link.
The matching costs at most twice the unweighted variance.
The new degree-weighted variance is at most \(q\) times that variance, giving the gap \(1-1/\sqrt8-2/q>1/2\).

### Edge estimate and covers

I compared (5)–(7) with [C760 (10)–(19)](../../claims/Yin_C_A0760_v1.md#linear-maps-for-two-tuples) and checked the exact case directly.
Each full edge occurs \(q\) times.
The weighted adjoints in \(JJ^*-LL^*\) cancel within each edge type and give the cross coefficients \(-1/q,1/M_h,-1/M_h\) at the apex and the two tips after the indicated unitary changes.
On retained faces \(VW^*=U\), giving precisely the required last cross term.
The two incidence deviations cost at most \(2/\sqrt8\) together and the absolute removed forms cost at most \(3/q\), even without a relation on the missing faces.
As \(DL=0\), invertibility of the left side of (6) and orthogonality of its two ranges give \(\ker D=\operatorname{ran}L\).
For (7) the extra identities give \(D_{\rm om}L=0\).
On the orthogonal complement of this kernel of \(D\), (6) bounds \(\|Da\|^2\) below by \(q(1-\delta)\|a\|^2\), while disjointness gives \(\|D_{\rm om}\|^2\le3\).

For \(a=Lf\) the same lower bound in (6) gives \(\|L^*a\|^2\ge(1-\delta)\|a\|^2\).
Together with \(\|L\|^2\le2\) this gives the contraction factor \(\sqrt{(1+\delta)/2}\) on the differences.
The total vertex weight is twice the edge count, so displacement below \(2(1-\theta)\) makes the summed displacement of the iterates strictly smaller than the initial norm.
The limit is nonzero and the tree edges identify all its entries.
Taking the smaller constant \(1-\theta\) meets the weak inequality in [C533](../../claims/Yin_C_A0533_v1.md#statement) and [Popa, Definition 4.1 (4.1.1), p. 32](../../literature/pdf/Pop07--arxiv-v8.pdf#page=32) with the whole group.

On a finite cover each missing corner is restored only in its link.
One lost diagonal term per edge costs at most \(1/q\) and the missing cross terms at its two ends cost at most \(2/q\) together.
No lifted missing triangle is required.
Ordering vertices by the three types makes the scalar maps the negative vertex coboundary and the usual face coboundary, with parallel edges distinct.
I checked the simplicial cohomology identification for a \(\Delta\)-complex in [Hatcher, p. 202](../../literature/pdf/Hat02--author-electronic.pdf#page=211).
The complexes are connected finite cell complexes with contractible local neighborhoods, so [Theorem 1.38](../../literature/pdf/Hat02--author-electronic.pdf#page=76) and [Propositions 1.31–32](../../literature/pdf/Hat02--author-electronic.pdf#page=70) identify finite index subgroups with fundamental groups of finite connected covers.
The closed arrays arising from real characters vanish on tree edges, so exactness forces zero on every edge.
Finite generation then implies finite abelianization by [Hungerford, Theorem II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102).

For attribution I checked the [2007 Bekka, de la Harpe and Valette draft, Chapter 5, p. 229](../../literature/pdf/BHV08--draft-2007.pdf#page=235), [Example 5.5.1 and Theorem 5.5.2](../../literature/pdf/BHV08--draft-2007.pdf#page=256) and [Theorem 5.5.4](../../literature/pdf/BHV08--draft-2007.pdf#page=260).
They describe the Garland, Żuk and Ballmann–Świątkowski precedent and the connected-link threshold \(1/2\) for the stated walks and actions.
[Babson and Welker, §4.1 and Corollary 4.1](../../literature/pdf/BW23--arxiv-v4.pdf#page=6) account for link components in scalar cohomology of simplicial posets.
These comparisons impose no extra simplicial or regularity assumption on the direct argument.

### The free kernel and the rational tests

For either list of faces, joining the copies of each tip by a tree adds \(2q(q^b-1)\) edges.
The tree at the base tip joins the spanning trees of the individual pieces.
The other \((2q-1)(q^b-1)\) edges occur in no relator.
Collapsing the joining trees gives the original union with the same based factors, by the graph and face presentations in [Hatcher, Proposition 1A.2](../../literature/pdf/Hat02--author-electronic.pdf#page=93) and [Proposition 1.26(a)](../../literature/pdf/Hat02--author-electronic.pdf#page=59).
In particular the whole groups have a nontrivial free quotient.
The raw matrix labels have polynomial inverses and the common left increment in (8) because the corresponding tensor factor squares to zero.
Their reductions have additive successive kernels starting at the trivial reduction modulo \(T\).

For every \(L\) in (1), \(D=L\cap Q_h\) has finite index in \(Q_h\).
The automorphisms by \(A\) fix the base tip and every path label, and \(A\) acts simply transitively on \(Z_{h,0}\) since first coefficients add and \(\pi(z_*)=0\).
The identity
\[
 \varphi_a(xy)(xy)^{-1}
 =(\varphi_a(x)x^{-1})\,x(\varphi_a(y)y^{-1})x^{-1}
\]
gives (10) after taking coinvariants.
Finite abelianization kills this map to a rational vector space.
The two return paths cancel in \(f_{az}f_{az'}^{-1}\), so summing over \(A\) gives zero while every summand has the same class as \(f\).
Division by \(|A|\) gives the first vanishing.
For normal \(L\), the map \(\bar b\otimes v\mapsto[bv]\) in (9) is well defined by normality and the balancing relation, with inverse \([v]\mapsto1\otimes v\).
Thus the vanishing is preserved by conjugation.
For arbitrary \(L\), its finite index normal core contains \(F\) and its coinvariants surject onto the desired ones.
This keeps the argument independent of any injectivity assertion for coinvariants mapping to the larger abelianization.
For example, the central subgroup generated by \(I+E_{13}\) in the upper unitriangular integral three-by-three group has nonzero rational coinvariants, while its generator is the commutator of \(I+E_{12}\) and \(I+E_{23}\).

For the chosen \(y\), \(A_v(\pi(y))\) has determinant \(-1\) even at two.
The degree \(2j\) coefficient of \(\Delta^j\) for \(j>0\) has first factor proportional to \(w_u(-u',1)\) with nonzero scalar because consecutive slopes alternate between distinct values.
The second factor is invertible.
Hence only row \(u'\) can meet the forest in C754 and at \(j=0\) there is no such row.
The based section cancels intermediate paths, and conjugation in the semidirect product translates the four letters of (11) by \(\Delta^j\) in the abelianization.
Their signs in path order are \(-,+,-,+\).
All four have distinct point and row pairs, are unassigned basis elements, and their first indices separate different \(j\).
This gives independence already after mapping to \(K_{\rm ab}\).
The abelianized triangle relation has \(x\)-index \(gL_{z,v}\) and both other indices \(g\), giving exactly the left module presentation displayed after (12).
Taking a finite quotient of \(B_0\) restricts to a finite image of \(B\), so equivariance gives the same vanishing after the additional identifications in that presentation.

The degree-one identification is the rational form of [Milne, version 4.03, II, Lemma 2.6, p. 76](../../literature/pdf/Mil96--v4.03.pdf#page=85).
The inverse on differences kills every product of two differences.
Choosing one positive letter per \(j\) uses the disjoint supports above.
The substitution is the truncated [Magnus expansion in Clay and Rolfsen, §3.2, p. 27](../../literature/pdf/CR16--arxiv-v1.pdf#page=34) with the other variables set to zero.
Every group word uses finitely many variables.
In degree \(s\) the resulting products are distinct noncommutative monomials, including words with repeated indices.
On the other hand \(I_D/I_D^2=0\), so every \(g_j-1\) lies in every power of \(I_L\) by inclusion.
For the stated extensions the kernel of the composite finite map is such an \(L\).
Its group algebra maps the augmentation powers into the corresponding powers of the nilpotent ideal, proving the annihilation assertion.

### Compression on one level

Every determinant slice has the same \(m_h=q^{3b}\) and the marked counts sum to \(n\), so some \(n_h\ge32m_h\).
In particular this level has a missing face, making \(C_h\) a quotient of \(G_h\).
The face relations survive inclusion into the ambient central extension since changing a path to the apex merely conjugates its based word.
The map on \(Q_h\) is injective by the free product decomposition and the generator of the remaining central kernel maps to an element of infinite order.
The same argument after quotienting gives the embedding with exact order \(l\), including \(l=1\).
Property \((T)\) passes to all these quotients.
Diffuseness and torsion-freeness of \(Q_h,G_h,C_h\) pass by subgroup inclusion.
For \(Q_h,G_h\) the angular circuit bounds persist on subgraphs of the original links, giving hyperbolicity by the finite-shape argument of C755.
Unital inclusion and iteration of the stably finite coefficient rings cover all the stated mixed products.

The level contains entire affine lines, so the original degree bound annihilates each weighted line sum and the original interpolation identities hold on the restricted grid.
At a mark the surviving term is \((h_{a,u}-1)g_x\), and the column permutation followed by right multiplication by \(-g_x^{-1}\) gives the claimed sign and width.
Since \(h_{a,u}=g_l^{-1}(g_lg_xg_r^{-1})^{-1}g_l\) maps to \(\zeta\), all the diagonal group elements have infinite order.
After restriction of scalars the two diagonal blocks in C753 (10) contribute \(am_h\log p\) and \(-an_h\log p\).
Each cyclic shift has Haar spectral measure, so the differences from the identity are injective with dense range and have logarithm zero.
The Schur calculation thus gives a finite negative value for both groups with the canonical group trace, unnormalized matrix trace and zero omitted.

For the cyclic quotients, inclusion preserves the direct finiteness and idempotent conclusions since the central cyclic subgroup is the same in the ambient group.
It also preserves stability on every power for a field of characteristic \(r\) when \(l\) is an \(r\)-power.
In characteristic \(p\), for a prime divisor \(d'\ne p\) of \(l\) the complementary average on the subgroup of order \(d'\) is a nonzero central idempotent divisible by \(1-\zeta\).
In its corner the identity of size \(an_h\) factors through \(am_h\) columns, giving a one-sided inverse pair of size \(am_h\) with nonzero reverse defect by C756.
Adding the complementary identity and embedding in the first factor preserves the defect on all powers.

### The two finite maps

Since the determinant is constant along each line, \(Y(ya_t(c))=Y(y)a_t(c)\).
Conjugation by \(S_u\) shifts the slope, so the alternate labels both gain \(a_v(-c)\) on the left.
The selected \(z'\) differs from \(z_*\) by a central last-layer element and \(Y(z')=I_2+U^bE_{12}\).
The signs in (11) then give \(I_2+U^b(N_{u''}-N_u)\), central of order \(p\) by the nonzero diagonal difference and the square-zero last layer.

For the additive labels \(d(ya_t(c))-d(y)\) is a multiple of \(w_t\).
The two transformations send that column to \(w_v\) and \(w_u\), respectively.
The changes in \(\alpha,\eta\) therefore cancel, and their difference is fixed by the common left matrix increment, proving independence of \(\xi\) along the line.
The semidirect product formula gives a cocycle whose restriction to \(F\) is additive and equivariant.
At \(z'\) the coefficient vector is \(-e_1\), giving (13) with the stated signs.
The two columns \(w_{u''},w_u\) are independent and both coefficients in the contraction against \((-u',1)\) are nonzero.
Thus the leading degree is exactly \(2j\), with a nonzero constant for \(j=0\).

For \(r\ge2J+1\) all these leading terms persist through \(j=J\).
The reduced target is a finite \(p\)-group and \(L_r\) acts trivially on the reduced vectors, giving the two independent lists in (14) also for \(J=0,r=1\).
The integral classes are torsion by rationalization and have order divisible by \(p\) by their nonzero images over \(k\).
An \(\mathbb F_p\)-linear projection onto the chosen independent coordinates gives a group map on \(L_r\).
For its elementary abelian target, commutation, the relations \(X_i^p=0\) and dimension \(p^{J+1}\) prove the truncated polynomial description.
The increasing-order products with exponents below \(p\) have distinct degree-\(s\) images, the elementary abelian case of [Webb, Theorem 6.4.1(2), pp. 95–96](../../literature/pdf/Web16--author.pdf#page=102), where all generator weights are one.
No independence of arbitrary reorderings in this test is required.

### Source coverage and limits

I checked the independent arrangements and relevant bindings of [R704](Yin_R_A0704_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding) and [R708](Yin_R_A0708_v1.md#finding).
Restoring each initial selector and excluding later decisions in memory reproduced the reviewed proposal blobs of C753–C756 v1 respectively.
I reuse their coverage of the original labels and determinant rules, free basis and sections, geometry and stability, and central order and ring tests at these unchanged inputs.
I checked the new rank, spectrum, component, kernel and finite-field arguments and the restricted interfaces above.
I accept the external mathematical inputs at their checked statements and applicability without a full review of their original proofs.
The proposal directly proves the polynomial bounds it uses, the matrix coefficient identity, the link estimates for these complexes and the assertions about augmentation and monomials.
I found no unresolved mathematical reliance or substantive attribution issue at this scope.

For [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question), the selected \(G_h,C_h\) have stable finiteness on every power and fail \(D\).
These tests leave their evaluation faithfulness, product permanence, the question on extension of scalars and residual finiteness of \(Q\) undecided.
No hyperlinearity conclusion follows for [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question).
The finite negative logarithms give neither divergence nor a failure of bounds at fixed complexity in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).
The modular results give no complex kernel dimension outside the lattice of [A0005 v1](../../tasks/Yin_T_A0005_v1.md#original-question).
This review assesses C765 alone and makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C765 v1 proposal](../../claims/Yin_C_A0765_v1.md#decision-initial) | Complete proposal and inputs at the specified blob. |
| [Finding](#finding) | [Conclusions](../../claims/Yin_C_A0765_v1.md#conclusions) | All five parts, fields, levels, subgroups, finite quotients, coefficient systems and limits. |
| [Finding](#finding) | [Product](../../claims/Yin_C_A0765_v1.md#a-random-product-with-a-large-regular-part) | Cardinalities, choice of measure and decomposition (4). |
| [Finding](#finding) | [Generic rank](../../claims/Yin_C_A0765_v1.md#a-nonzero-jacobian-minor) | Rational inverse, determinant chart and rank in every characteristic. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_A0765_v1.md#counting-regular-inputs) | Exceptional probability and all regular fibers. |
| [Finding](#finding) | [Small representations](../../claims/Yin_C_A0765_v1.md#small-irreducible-representations) | Dimension bound, root and torus characters, characteristic two. |
| [Finding](#finding) | [Link spectrum](../../claims/Yin_C_A0765_v1.md#the-other-representations-and-connectedness) | Convolution bound, generation, incidence spectra and connected components. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_A0765_v1.md#removing-the-marked-triangles) | Matching and weighted variance bounds. |
| [Finding](#finding) | [Hilbert estimate](../../claims/Yin_C_A0765_v1.md#the-hilbert-space-estimate) | Weighted adjoints, (5)–(7), exact kernel, missing forms and comparison. |
| [Finding](#finding) | [Property and covers](../../claims/Yin_C_A0765_v1.md#property-t-and-finite-covers) | Contraction, fixed vector, scalar cohomology and finite abelianization for both complexes. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_A0765_v1.md#free-factors-and-the-matrix-labeling) | Based inclusions, rank, (8) and congruence quotients. |
| [Finding](#finding) | [Vanishing](../../claims/Yin_C_A0765_v1.md#classes-undetected-by-finite-quotients-of-the-label-group) | (9)–(11), common fiber and passage from normal cores. |
| [Finding](#finding) | [Independence](../../claims/Yin_C_A0765_v1.md#independence-in-the-free-kernel) | All conjugates in (12), degree, forest, abelianized presentation and finite base change. |
| [Finding](#finding) | [Rational products](../../claims/Yin_C_A0765_v1.md#all-rational-augmentation-truncations-on-the-inverse-images) | Statement and proof for all ordered products, vanishing on inverse images and nilpotent targets. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) | Restricted interpolation, embeddings, property (T), geometry, ring tests, orders, sizes and logarithms. |
| [Finding](#finding) | [Alternate labels](../../claims/Yin_C_A0765_v1.md#a-finite-quotient-with-a-central-image-of-the-family) | Common central image and its exact order. |
| [Finding](#finding) | [Cocycle and finite characteristic](../../claims/Yin_C_A0765_v1.md#a-cocycle-separating-the-conjugates) | Statement and proof of (13)–(14), every stated precision, integral torsion and graded products. |
| [Finding](#finding) | [C753 labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Common increments and congruence filtration. |
| [Finding](#finding) | [C753 logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Scalar restriction, Schur elimination and trace normalization. |
| [Finding](#finding) | [C754 basis](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Unassigned generators and the full list of relations. |
| [Finding](#finding) | [C754 section](../../claims/Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) | Translation action and embedding. |
| [Finding](#finding) | [C754 complex](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Edges, tree paths and based section. |
| [Finding](#finding) | [C754 arrays](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Line sums, permutation and signs on restriction. |
| [Finding](#finding) | [C755 incidence](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Parameters, directions, grid, girth and leading term. |
| [Finding](#finding) | [C755 metric](../../claims/Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Full and punctured complexes, angular links and diffuseness. |
| [Finding](#finding) | [C756 statement](../../claims/Yin_C_A0756_v1.md#statement) | Ambient groups, free kernel and ring properties. |
| [Finding](#finding) | [C756 central generator](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Relations, central orders and injections. |
| [Finding](#finding) | [C756 scalar tests](../../claims/Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup) | Direct finiteness and idempotents. |
| [Finding](#finding) | [C756 matrices](../../claims/Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | Central corner, square pairs and all stated characteristics and powers. |
| [Finding](#finding) | [Hatcher covers](../../literature/pdf/Hat02--author-electronic.pdf#page=76) | Theorem 1.38 with Propositions 1.31–32 at p. 61. |
| [Finding](#finding) | [Hatcher edges](../../literature/pdf/Hat02--author-electronic.pdf#page=93) | Proposition 1A.2. |
| [Finding](#finding) | [Hatcher faces](../../literature/pdf/Hat02--author-electronic.pdf#page=59) | Proposition 1.26(a). |
| [Finding](#finding) | [C760](../../claims/Yin_C_A0760_v1.md#linear-maps-for-two-tuples) | Exact operator argument and iteration as precedent. |
| [Finding](#finding) | [C533](../../claims/Yin_C_A0533_v1.md#statement) | Property (T) convention. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=235) | Chapter 5 attribution and §5.5 comparisons. |
| [Finding](#finding) | [BW23](../../literature/pdf/BW23--arxiv-v4.pdf#page=6) | Scalar comparison in §4.1. |
| [Finding](#finding) | [Rot23](../../literature/pdf/Rot23--arxiv-v1.pdf#page=6) | Corollary Q2. |
| [Finding](#finding) | [BSVX21](../../literature/pdf/BSVX21--arxiv-v1.pdf#page=2) | Definition 1.1 and Corollary 1.3, with Lemma 2.4 at p. 4. |
