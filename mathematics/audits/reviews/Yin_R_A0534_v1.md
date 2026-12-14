---
author: Yin
---

# Independent review of soficity and mixed integral ranks for the finitely presented coloring groups

## Finding

At 2026-12-14T09:33 UTC I found that the entire argument of the [C588 v1 candidate](../../claims/Yin_C_A0588_v1.md#decision-initial) dated 2026-12-14T09:26 UTC establishes its statement.
I reviewed the unfiltered Git blob 1422301fe41069bd291cc84979c698e744003595 for Yin in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without the developers' dialogue, defenses or prior findings on the candidate.
I formed my findings from the candidate, its mathematical inputs, the Task contracts, the source records and the ES10 and Wad15 originals before consulting the supporting project reviews and a format example.
I then checked the relevant AM15, JZ19 and ES05 passages in the originals as well.
I matched C585 v1 and C586 v1 to the unfiltered blobs 77cf63bb61bc78eee882ae6a335da26e62b2d543 and e0ba6898846f26d20a18d02341afbda5ffca8a02 checked in [R531](Yin_R_A0531_v1.md#finding) and [R532](Yin_R_A0532_v1.md#finding).
Their assessments remain separate decisions.

The exact coloring suffices for soficity of both groups.
The rank conclusion covers mixed finite products of the indicated kernels with repetitions and with any additional group satisfying the finite table condition, even if the dimension of its matrix model varies.
The determinant conclusion allows any sofic additional factor.
I found no remaining mathematical gap at these scopes.

### The finite graphs and the algebra

The separating representations of C585 detect a changed free generator in a sufficiently long truncated expansion or a nontrivial left multiplication on the empty word.
Reduction retaining one nonzero entry per difference separates the prescribed finite set.
Taking the joint image with the action on the coloring preserves this separation.
In the halting case the regular action in C585 carries the required coloring by pullback from the test subgroup.
At each pruning step the bijection by \(s\) pairs occurrences at \(ws\) with occurrences at \(w\), so every occurring pattern survives.

Each nonzero residual has a coefficient one at a site \(s\ne 1\) retained in \(C_n\).
Replacing that basis element by the residual and one at the identity by \(a\) still gives a basis.
Each loop uses at most one residual.
The graph quotient respects commutation even on identified sites because the site groups are abelian.
For a fixed reduced expression, equality of two positions and equality of their difference to any member of \(C^{-1}C\) stabilize simultaneously.
Thus no new shuffle enabling a join appears in any of its reduced vertex lists.
Membership in the original clique is detected by support, and on it every edge test, including the integral condition at \(j\), is unchanged.
This excludes new HNN pinches in either orientation.
The quotient \(E\) uses the unchanged acting entries, so every lift of a kernel element is in the kernel.
Doubling commutes with the site maps and moves the subgroup for \(x_i\) onto the one for \(x_{i+1}\).
The height detects a nonzero exponent of \(t\), and otherwise the previous tests suffice.
Pairwise differences and separate tests on the finitely many factors give the asserted marked convergence.

In the free algebra, identifying monomials related by the prescribed swaps gives a basis indexed by shuffle classes.
Multiplication concatenates classes, so the two-sided ideal of the forbidden monomials is spanned by exactly the classes admitting a forbidden factor.
In (3) the product of two linear forms from one site vanishes, giving the additive law and inverse \(1-w_F\).
Integral invertible changes within a site and permutations preserving adjacency respect the defining relations, as does deletion of variables.
For a reduced word of length \(h\) the term of degree \(h\) takes one variable from every syllable.
Any forbidden join for such a choice would join the corresponding graph syllables.
Within each site the ordered sequence of variables is invariant under shuffles, so the class determines the variable chosen at each occurrence in the original list.
Its coefficient is the product of the chosen coefficients without a multiplicity factor.
One choice of \(k\) covers the finitely many required lengths, and only finitely many odd primes divide any of the selected nonzero numerators.
On a clique the linear component records all entries, and their vanishing makes every individual site image trivial.
The reduction of \(T\) acts on the finite algebra by C586 (4), so recording this reduction separately also detects nontrivial acting entries.
This proves the residual finiteness used later.

### The kernels and the shifted incidences

The kernel of the site action in \(\Lambda\) fixes \(N_n\), giving the direct product vertex for the first projection.
For the second, the \(L\)-representatives commute with every loop and with each \(c\), leaving only the indices in \(\Lambda/\Lambda'\).
In either kernel moving representatives through a word leaves vertex corrections in the vertex kernel.
An expanded pinch requires \(c^{-1}vc'\) in the original edge group, whose \(\Lambda\)-projection is trivial.
The respective quotient forces \(c=c'\), after which conjugating back gives exactly the translated subgroup in (4), with \(T'\) in the second kernel.
This proves injectivity even if two distinct representatives induce the same site permutation.

At \(s\xi\) the translated indicator sum for \(\alpha(ws)=i\) coincides with the indicator sum for \(\alpha(w)=i\) there.
Consequently (5) kills every residual.
The shear for \(b_j\) adds \(P(j)\) to the image of \(a\), and the shears by residuals preserve that image.
Doubling on one pattern support preserves the other indicators, including any with empty support.
Translation permutes the triangular factors.
The right Følner sets from C557 and C577 therefore apply, and \(m'M_f=m\) gives (6) before any reduction.
All these transformations fix \(P(j)\).

The finite list includes both sides of each pinch.
Its common denominator lattice is invariant under the integer operations of \(T\), and reduced site words over the lattice remain reduced in \(N_n\).
The additive image in (7) is finite since the finitely many lattice generators have bounded dyadic denominators after applying \(mP\).
One multiple of all the exponents and \(p\) suffices for the action on the two images, including the inverse matrices since the linear determinants are one.
The modulus can be enlarged to detect the required acting entries independently of the graph images.

On \(B(E_f^-)\) the first graph kernel test is membership of all four entries in \(pD_n\).
For a summand \(E_f\), projection along the complement gives \(E_f\cap pD_n=pE_f\), preserved by \(\theta_f\) and its inverse.
For \(x_i\) the identity map alone suffices.
The second tests agree by (6) and the \(T\)-tests coincide.
Equality of the kernels gives (8) on the whole indicated source with image the entire indicated target.
The restriction to \(E_f^-\) and \(E_f^+\) avoids any assumption that inverse doubling preserves the lattice.

For exclusion from the edge image, the finite quotient of \(\Lambda_0\) detects every required nontrivial entry.
If the graph entry \(w\) is outside the clique, equality to a clique image would force equality to the image of \(\rho(w)\) by algebra deletion, contradicting separation of \(w\rho(w)^{-1}\).
Inside the clique, reduction of a nonzero complementary coordinate detects failure of the summand condition in degree one.
For \(x_i\) this first restricts the remaining test to \(Rj\).
If the class of \(\lambda\mathbf1\) agrees with that of \(2^{i+1}u\mathbf1\) for an integer \(u\), evaluating at one point of \(X\) gives
\[
                \lambda-2^{i+1}u\in 2^{l+1}\mathbb Z
                                      \subseteq 2^{i+1}\mathbb Z .
\]
This forces membership for every \(-l\le i\le l\), even when the image of the tested subgroup is nonzero.
The exclusions apply on both restricted sides of (8).

### Permutations and soficity

Reading \(fgf^{-1}\) from the right starts at \(m'\), goes to \(m\), uses the \(m\)-factor for \(g\) and returns by \(f_m\).
Equation (8) then gives the \(m'\)-factor for \(\theta_f(g)\), and the reverse pinch uses the inverse correspondence.
Vertex products stay in one factor.
Any pinch of indexed letters in a reduced reading would require opposite signs of the same original letter and membership already excluded above.
Thus the auxiliary group separates all required nonidentity readings, including pure vertex readings.

In the finite union of visited vertex orbits used in C577, each partial stable letter bijects entire source orbits with target orbits.
The remaining free orbits have equal sizes and counts, so the equivariant completions preserve all conjugations and the tested paths.
This gives one finite image detecting all the nonidentity readings.
On the good starting fibers left multiplication by those images has no fixed points.
The excluded fraction is bounded by the sum of the boundary losses for the finite list of partial products.
Taking representatives for a multiplication table and testing their products and distinctions proves soficity.

The finite extension argument of C555 uses common permutation tests on the kernel coordinates and a regular quotient coordinate, which also works with torsion.
Every finite table in \(J_n\) lies in some \(J_{n,l}\), and every finite table in \(J\) embeds in a sufficiently late \(J_n\).
In the unrestricted product the shifted value \(\alpha^{-(i-1)}(g)\) equals \(\alpha^{-i}(\alpha g)\).
The height and zeroth coordinate prove injectivity.
C555 therefore applies to the doubling extension and restriction gives the subgroup assertion.
Products of the finite models detect a nonidentity at any nontrivial coordinate.

### Filtrations with an additional factor

For (10) the finite image of \(B\) acts on \(A_i\) because \(A\) is normal.
The map on \(A\) is equivariant, while the separate \(B_0\)-coordinate retains the entire subgroup even if the original finite images intersect.
The maps are onto, fix every named element of \(B_0\) and eventually preserve nonmembership by separation of the \(A\)-component.
The normal core of \(B_0\) in \(F_i\) reduces C417 (6) to the identity inclusion.

The common actions give mutually inverse maps between the amalgam and the displayed semidirect product by their generator relations.
Projection onto \(B_0\) and the action through \(\Pi\) together detect every element since the second map is faithful on the free product kernel.
The latter semidirect product with \(\Pi\) is the amalgam of the finite groups \(A_{i_j}\rtimes\Pi\) along \(\Pi\).
Iteration of ES10 applies to this finite common subgroup.
The other factor \(B_0\) is sofic by restriction and products.
The proof keeps distinct copies for repeated indices and gives every pure and mixed amalgam required by C460.
Each normal form involves finitely many tests, which stabilize along every sequence with both indices tending to infinity independently.
On a fixed finite marking the sofic determinant bound gives the common constant zero for C476, yielding exactly the rank convergence required by the second transfer.

Clique deletion followed by projection on all four entries commutes with C586 (4), giving the required retract with \(T'\) fixed.
On \(Rj\) scaling by \(2^{-i}\) is invertible and takes \(2^{i+1}\mathbb Zj\) onto \(2\mathbb Zj\).
In C578 the smaller group has finite index in every larger intermediate lattice group, giving finite invariant coset tests and finite-index intersections with every conjugate there.
This comparison works with the same countable sofic \(W\).
The kernel \(\Lambda_1\) of the finite action is residually finite and centralizes \(G_n'\).
All powers of \(G_n'\times W\) are sofic, so C459 (2) applies with the trivial subgroup of \(\Lambda_1\).
The final finite-index comparison uses C417 (6) again.
For each fixed projection the union of the finitely many exceptional parameter sets is null, proving (9) by transitivity.

### Vertex products and the return to the stated groups

Under the table hypothesis, finite cyclic tables exclude torsion in \(H\), and congruence reductions separating each finite image give soficity.
In C586 the kernel on the vertex is torsion-free by projection to \(T'\times\Lambda'\) and torsion-freeness of the graph product.
Every finite-order element of \(J'\) is conjugate into this vertex kernel by the tree action on a finite family of loops and normality.
Projection onto the height then excludes torsion in \(\widehat K_e\), hence also in \(Q\times H\).
For \(T'\) the upper right block of a product is \(3(v+\ell v')\), giving an injective homomorphism at level three.
In the rescaled C585 representations of \(\Lambda'\), a block from degree \(s\) to \(t>s\) acquires \(3^{t-s}\), and the diagonal blocks are identities modulo three.
Block sums and the given table of \(H\) therefore separate a prescribed finite table of the whole base.
Tables on balls preserve the identity, inverses and each fixed word through its successive prefixes, so the marked image subgroups converge even without a homomorphism on \(H\).
For \(I+3M_d(\mathbb Z_3)\) the congruence layers are elementary abelian and the group is an open analytic matrix ball.
Cubing raises the minimum valuation of a nonzero deviation from the identity by exactly one, while powers prime to three preserve it.
This verifies the torsion-free analytic pro-three hypotheses of JZ19 at each size.
Subgroup restriction and C476 on the residually finite images give integral complex ranks for \(Q_0\).

For each nonidentity element of the graph kernel product choose a nontrivial coordinate.
Equivariance in (3) identifies conjugation of its left multiplication with left multiplication by the translated unit.
The chosen element moves the algebra unit, while on every successive degree quotient the kernel acts trivially.
The degree-one action is the tensor of the four-dimensional rational action with the finite permutation representation.
Multiplication surjects from its tensor powers onto the higher graded pieces equivariantly.
The quotient and tensor rules of C428 give (F) on all layers, including the trivial constant layer.
Thus its separation criterion applies to the entire vertex product with \(H\).

At each loop replacement the remaining factors form a countable sofic group after finite support restriction on \(H\).
The loop relations centralize this factor, and both incidences satisfy (9).
The induction hypothesis on the vertex gives integral edge ranks by restriction and hence rank closedness at each edge.
C417 (5) preserves the additive nullity group \(\mathbb Z\), giving integer ranks by subtraction from the column count.
The union over loop intervals uses finite support, and the limit in the site quotients uses C476 with constant zero again.
For each doubling extension a right unitary shift gives nonnegative heights.
The sections in C509 (1) have coefficients \(\alpha^{-b}(a_{b-i})\) in the complex group ring of the preceding product.
Their rank increments are integers converging to the required rank, including for rectangular and singular matrices.
Restriction to the finitely generated support subgroup of \(H\) preserves the spectral laws and ranks by right cosets, so the conclusion holds for all cardinalities.

### Source checks and limits

I checked AM15, arXiv v3, pp. 7–9 and ES10, arXiv v2, Theorem 1 on p. 2 at statement level and accept them for the indicated graphs and finite common subgroup.
For HNN normal form I used the DW13 v3 inspection in C377 v3 and the two orientations checked in R522 and R532.
I checked JZ19, journal pp. 467–468, Corollary 1.2(4), including the discrete convention.
Inverting group labels and transposing indices converts the left column calculation to the right row calculation with the same summed trace.

I checked ES05, arXiv v2, Definition 1.1 and pp. 16–18 through Theorem 5.
For an integral matrix \(B\), taking \(A=B^*B\) there gives \(\Delta=(B^*B)^2\) and hence four times the logarithm on the strictly positive singular values of \(B\).
The [repeated condition on p. 17](../literature/ES05/Yin_U001.md#columns-of-the-finite-approximation) would assign both prescriptions to a good column.
I also checked the [permutation proof in C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) with [R393](Yin_R_A0393_v1.md#determinants-and-center), which avoids that line.
The finite Gram matrices have positive eigenvalue product at least one, including the empty product.
Word moments give weak convergence with trace divided only by the number of sites, and the upper semicontinuous truncated logarithms with value zero at zero give the required nonnegative bound in the limit.

Wad15, arXiv v2, Proposition 4.4 and Lemma 4.7 supply a comparison for right-angled Artin groups.
I checked the [last index and remainder in Lemma 4.7](../literature/Wad15/Yin_U001.md#wad15-u001) against pp. 6 and 9.
The direct coefficient argument of (3) uses the entire ordered list and works without any condition on a higher remainder, so neither slip affects it.
I found no unresolved source issue for C588.
I did not re-audit the complete external proofs, test a particular machine or assess completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0004](../../tasks/Yin_T_A0004_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0588_v1.md#decision-initial) | The open decision of 2026-12-14T09:26 UTC and its selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0588_v1.md#statement) | Exact coloring including halting, soficity of both groups, all mixed products with repetitions, the finite table hypothesis and the separate determinant assertion for arbitrary sofic factors. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0588_v1.md#argument) | Whole proof through (1)–(10), including finite site quotients, the algebra, both kernels, all shifted letters, the permutation and filtration arguments, rank limits and cyclic extensions. |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#argument) | Pruning and the halting model, clique and loop domains, normal forms, the action (4), doubling, finite quotient and torsion-free kernel as checked in [R532](Yin_R_A0532_v1.md#finding). |
| [Finding](#finding) | [C585](../../claims/Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel) | Separating quotients, level-three representations and the [exact model](../../claims/Yin_C_A0585_v1.md#an-exact-model-on-a-finite-quotient) as in [R531](Yin_R_A0531_v1.md#finding). |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#argument) | Kernel graphs, coloring coordinates, matched subgroup images and finite path completion as in [R522](Yin_R_A0522_v1.md#finding). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) | Triangular Følner sets and the [congruence group](../../claims/Yin_C_A0557_v1.md#the-specified-acting-group) in every size as in [R501](Yin_R_A0501_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Finite extension and [unrestricted wreath product](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) arguments at the scope of [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [C578](../../claims/Yin_C_A0578_v1.md#filtrations-at-the-new-incidences) | Finite simultaneous action and dyadic line comparison with arbitrary countable sofic factor as in [R523](Yin_R_A0523_v1.md#finding). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 2–3, finite index, amenable action, closed edge rings and graph nullity formula as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Direct factor comparison (2) with trivial amenable subgroup and sofic coefficients as in [R401](Yin_R_A0401_v1.md#coefficient-descent). |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed common subgroup, distinct copies and independent limits of both indices as in [R402](Yin_R_A0402_v1.md#filtration-limits). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 3 for each finite marking and rectangular complex word matrix with constant zero as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Kernel separation by filtered rational representations and [operations on (F)](../../claims/Yin_C_A0428_v1.md#operations-on-the-representations) as in [R370](Yin_R_A0370_v1.md#unipotent-extensions). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Equation (1) for the limit of rectangular section rank increments as in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal pp. 467–468, Corollary 1.2(4), discrete group convention and subgroup restriction. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, Theorem 5, integral matrices, zero omitted and sum trace with the model qualification above. |
| [Finding](#finding) | [ES10](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | ArXiv v2, Theorem 1 for the finite action image as common amenable subgroup. |
| [Finding](#finding) | [Wad15](../../literature/pdf/Wad15--arxiv-v2.pdf#page=8) | ArXiv v2, pp. 6, 8–9, Proposition 4.4, Definitions 4.5–4.6 and Lemma 4.7 for comparison only. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#statement) | Convention for embeddings of finite multiplication tables alone. |
| [Finding](#finding) | [AM15](../../literature/pdf/AM15--arxiv-v3.pdf#page=7) | ArXiv v3, Theorem 2.2, support and deletion retractions in the graph products used by C586. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | DW13 v3, pp. 22–25, vertex embedding and both HNN orientations. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Additional check of the permutation proof of the determinant bound as in [R393](Yin_R_A0393_v1.md#determinants-and-center). |
