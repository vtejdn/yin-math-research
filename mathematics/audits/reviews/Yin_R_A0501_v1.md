---
author: Yin
---
# Independent review of the coloring construction and integral ranks on all finite powers

## Finding

At 2026-12-14T04:08 UTC I concluded my independent review for Yin of the entire [open candidate C557 v1](../../claims/Yin_C_A0557_v1.md#decision-initial) dated 2026-12-14T04:01 UTC, unfiltered Git blob `844bed2f1026384a7abf0253bf16d8987aacd9ef`.
I worked in a separate agent context and took no part in proof development.
I received the candidate locator and hash, the scope and the relevant inputs without the proposer's dialogue, defenses or prior verdicts.
I formed my initial findings from the candidate, mathematical inputs, Task contracts and source passages before consulting any earlier project reviews or sample review.
I then compared the unchanged inputs with the findings identified below, including [R500](Yin_R_A0500_v1.md#finding) on C556 v1 at unfiltered Git blob `97788031a59148662a5d6c0ad24c5d99a6c4d21c`.

**Mathematical finding.**
The argument establishes both implications and the stated group hypotheses for the example in C555 (3).
The first implication uses the simultaneous tests in C556, whose application I checked here and whose proof is covered by R500.
The second gives one sofic quotient detecting \(w_*\) with infinite order and one normal torsion-free subgroup satisfying the stated index bound and complex strong Atiyah on every positive finite direct power.
The algorithm produces a finitely generated recursively presented group from the finite data without using the model size.
I found no remaining mathematical gap at these scopes.

### The subgroups and the finite tests

The bilinear cross term in \(N(D)\) is preserved by \((u,v)\mapsto(uh^{-1},hv)\) and gives \(U_i(d)V_i(1)=Z(d)V_i(1)U_i(d)\).
For \(D\) free abelian of finite rank the commutators for a basis generate the center coordinates, so the coordinate generators and elementary matrices generate \(B(D)\).
All operations for \(D_0\) are effective over the integers, including the inverse and the test for the identity.
Thus enumerating its trivial words and adjoining the finite relations gives the claimed algorithm.
When the list of allowed patterns is empty the trivial output satisfies both implications vacuously.

I checked [EJZ10, arXiv v2, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) for the finitely generated unital ring \(\mathbb Z\) and size three.
I also checked [Sha99, Theorem 2.1, p. 152](../../literature/pdf/Sha99.pdf#page=9) for the four elementary matrices and four signed coordinate translations in \({\rm SL}_2(\mathbb Z)\ltimes\mathbb Z^2\).
The invariant area form identifies the dual lattice action with the usual one.
If the projections of the almost invariant vectors onto the orthogonal complement of the plane-fixed subspace had norms bounded away from zero along a subsequence, normalizing them would contradict Shalom's \(1/10\) test there.
Normality of the plane in this smaller semidirect product makes that complement invariant there.
The analogous projection for \(L\) uses property (T) of \(L\).
Twice the distance to each fixed subspace bounds all corresponding displacements.
There are finitely many coordinate planes for each fixed rank, and their commutators control the central multiples uniformly.
The factors \(U(u),V(v),Z(z-uv)\) followed by a member of \(L\) give a bounded product of the controlled elements.
Once the uniform displacement is below \(1/2\), the closed convex hull of the orbit lies within distance \(1/2\) of the chosen unit vector and has a nonzero invariant minimum-norm point.
The same reasoning applies to rank zero using just the column planes and \(L\).

Every \(\Delta_z\), including \(\Delta_0\), is a finitely generated Kazhdan quotient of the corresponding subgroup constructed above.
Each conjugation in (3) carries the indicated generators of \(\Delta_z\) onto generators of \(\Delta_{z'}\), since \(L\) and the columns are fixed.
The image of \(Z(z)\) is central in \(\Delta\) and belongs to \(\Delta_z\).
Thus the two inclusions in C556 (1) at \(v,\tau_hv\) and its conjugation rule (2) give (4) on one subsequence.
Only the exponents of two must agree across an inclusion.
For a finite subgroup its actual orders give the same tests, including order one.
The tests may include all subset sums, their defining identities, doubles and the derived pair \(a,a\) for each \(g_s\), obtained by summing both sets of relations at \(w=1\).
There are finitely many such tests.
Since \(Z(j)^2\in\Delta_{2j}\) and \(x\) centralizes that subgroup while the commutator survives, C556 (3) gives \(|Y|/|V_n|\ge 1/2-o(1)\).

I checked the [extraction in C553](../../claims/Yin_C_A0553_v1.md#comparing-the-orders-and-recovering-the-coloring) directly with (4), then compared [R496](Yin_R_A0496_v1.md#varying-thresholds-and-the-restricted-coloring).
At \(\tau_{d_\alpha}^{-1}v\) the exponent for \(a_\alpha\) becomes \(\max(p_\alpha-1,0)\), and either indicated positive threshold \(M\) is unchanged off vanishing weight.
The strict inequality after transport is equivalent there to \(p_\alpha\le M\) before transport.
Uniformity of the permuted vertex gives \(\Pr[p_\alpha=M]=o(1)\), even for a varying threshold.
This excludes positive ties and equality to positive \(q\).
A unique top exponent \(p>0\) survives in a sum since the product of the odd parts times \(2^{p-1}\) leaves only one term of order two.
Thus \(k_v(a)=q>0\) has vanishing probability, and transport by \(b_0\) gives the same for \(a+j\).
If all \(p_\alpha<q\) on \(Y\), the unique top term in \(a+j\) would be \(j\).
Consequently the maximum is unique and exceeds \(q\) outside a vanishing fraction of \(Y\), also for one allowed pattern.

A subset has that exponent precisely when it contains the maximizing pattern, with the empty sum of exponent zero.
The preserved total exponent and the color equations therefore give \(\alpha_{\tau_{g_s}v}(w)=\alpha_v(ws)\) with vanishing error.
Completing each restricted permutation costs \(o(|Y|)\) points in either direction.
Changing variables gives the inverse-letter equation, and taking preimages of exceptional sets through the completed permutations bounds each path error by the sum of its step errors.
The prefix induction with rightmost letter acting first and the finitely many relator tests give the joint assertion (1) for every positive tolerance.

### The exact model and the finite approximations

The pattern indicators sum to one on \(X\) even if some are zero, and left translation by \(s\) takes the set for \(ws,i\) onto the set for \(w,i\).
The doublings and shear act invertibly over the dyadic rationals and give every row of (3).
The second constant coordinate of the image of \(j\) excludes \(Z(j)\) and its inverse from \(B_*\), while \(2j\) lies in \(D_*\).
Both types of potential pinch, including the joins of successive commutators, are excluded.
I checked the base injection and preservation of the stable letters in [DW13, arXiv v3, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii).
Hence every positive power survives.

The two maps in (6) are inverse because \(B_*\) fixes the distinguished free generator and centralizes \(x\).
In the triangular group a fixed left multiplier permutes the sites, shifts each exponent by a bounded amount and adds \(b_0'2^a\) to each corresponding lower entry for fixed dyadic \(b_0'\).
For \(|a|\le n\) this belongs to the mesh eventually and costs \(O(2^{-n})\) of the interval, besides the \(O(1/n)\) exponent loss.
The number of sites is fixed.
Right cosets of \(M\) are preserved by left multiplication from \(M\), so a piece with at most the weighted mean loss gives the subgroup test.

Since \(K\) acts trivially on \(B\), the stabilizer in \(B\times K\) of \(t_m B_*\) is \(m(B_*)\times\{1\}\).
This gives exactly the orbits claimed for (7).
Clearing denominators of \(m\) and \(m^{-1}\) gives the lattice inclusions in a common \(D_n\) for finitely many orbits.
Removing the linear and column coordinates on the right leaves the additive \(U,Z\) coordinates, in which the image lattice has finite index.
Reduction in a lattice basis and reduction of \(L\) thus supply separation in \(B_n\), while the permutation actions on its finite coset sets preserve all tested translations.

For a reduced free product word one can choose a finite quotient of each factor retaining all its nontrivial syllables simultaneously by taking products.
The steps for any one factor have disjoint endpoints because consecutive factors differ, so their regular orbits extend to actions on the same finite set and the word moves its starting point.
This proves residual finiteness of \(P_0\) and hence \(K\).
Separating the \(K\) coordinates and using separate site sets for different \(m\)'s preserves the required distinct letters, including all translates used in the table.
Free reduction therefore preserves exactly the tested word products and distinctions.
Intersecting the finitely many images of a separating normal subgroup of the free group under the finite acting group gives a finite quotient of the semidirect product still separating the table.

Write \(c_y(m):=s(\bar y m)^{-1}y s(m)\).
Then \(c_y(\bar z m)c_z(m)=c_{yz}(m)\) by cancellation.
One finite table including the identity realizes these products over the chosen Følner set.
On the common interior the first coordinate detects nontrivial quotient elements and the regular translation detects nontrivial kernel elements.
The loss upon completion lies in finitely many translated boundaries.
This proves soficity of \(J\) using only local embeddings for (7).

### The normal subgroup and both incidences of each loop

The projection onto the two finite quotients respects all loop relations and restricts on the vertex to a map with kernel \(V'\).
Its image has order at most (2).
A torsion element of the kernel in \(P_0\) would be conjugate into a factor, where normality reduces the test to \(\Lambda'\) or the free factor.
Within \(B'(D)\) the level-three calculation excludes torsion in \(L'\), and projecting onto \(u,v\) and then inspecting \(z\) excludes it in \(N(D)\).
The remaining kernel in (6) is free.
This proves torsion-freeness of \(J'\).

Each coset of \(V'\) in \(V\) has a representative of the form \(h_0r\) with \(h_0\in L\) commuting with the added letters and with the chosen \(r\).
Pushing the representatives right therefore needs just the conjugates \(rhr^{-1}\), and a word in the kernel ends in \(V'\).
Both \(E_h\) and \(E_h\cap V'\) are preserved by \(r\), and each prescribed automorphism preserves the latter intersection.
For either sign a pinch after expansion requires \(r^{-1}v r'\in E_h\).
Projection to \(\Lambda/\Lambda'\) forces equality of the representatives, leaving precisely \(v\in E_h\cap V'\).
This was already a pinch before expansion.
The normal form also applies successively because a reduced intervening subword with earlier letters cannot lie in the vertex group.
Thus the asserted graph gives all of \(J'\) with injective incidences.

### Rank comparison with additional direct factors

In the block representation \(u\) has size \(2|X|\) by three and \(z\) is a column of length \(2|X|\).
The cross term in block \((1,3)\) is \(uv'\), and diagonal conjugation acts on \(u\) by a permutation on the left and the inverse natural matrix on the right.
The kernel \(N(D)^l\) is faithfully represented by the direct sum.
The initial block flags give rational layers through \((L'\times\Lambda')^l\) with finite image or dimension at most three, satisfying (F) of [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces).
The base is torsion-free and residually finite, and its integral ranks are the stated product hypothesis.
Thus the separation criterion checked in [R370](Yin_R_A0370_v1.md#triangular-groups-and-the-passage-to-marked-limits) applies to each vertex power independently of the size of \(X\).

For (8) take \(B'(D)\times W_0\) as coefficient group, \(\Lambda_1\) as sofic factor and its trivial subgroup in [C459 (2)](../../claims/Yin_C_A0459_v1.md#statement), as checked in [R401](Yin_R_A0401_v1.md#direct-products-cardinalities-and-graph-groups).
The finite powers of the coefficient group are sofic by products of permutation models and subgroup restriction, so the determinant hypothesis holds on every power.
The action of \(\Lambda_1\) on \(B'(D)\) is trivial and its index in \(\Lambda'\) is finite.
For a finite-index inclusion, applying C417 (6) with the normal core gives the identity inclusion inside that core and a finite quotient.
Equality of the filtrations is transitive since the two exceptional parameter sets have null union for each fixed projection.

For (9) every finite test lies in \(B'(D_n)\times W_0\) for sufficiently large \(n\).
The orbit of the identity coset under this subgroup is finite, giving zero boundary.
For any point take \(n\) large enough for a representative to belong to \(B'(D_n)\times W_0\).
Its stabilizer and the original subgroup both have finite index there, so their intersection has finite index in the stabilizer.
[C417, part 3](../../claims/Yin_C_A0417_v1.md#conclusions) gives (9), hence equality at both ends of all loops by (8).
I checked these applications against [R359](Yin_R_A0359_v1.md#rank-filtrations).

With integral vertex ranks the edge nullities are integral by restriction to cosets.
Their denominator is one, so each edge regular closure is rank closed as required for C417 (5).
The product graph presents \(J'\times W_0\) since all loop letters commute with the added factor.
Its additive nullity group is that of the vertex, hence \(\mathbb Z\), using the summed matrix trace.
For fixed \(l\) the induction starts with \((V')^l\) and replaces a single factor at each step.
The other \(l-1\) factors form a countable torsion-free sofic group, trivial when \(l=1\).
This avoids any assumption that integral ranks pass to arbitrary direct products.
Intersecting the image of \(P\) with \(J'\) gives a normal subgroup of that image with the same upper index bound, and its powers embed in the corresponding powers of \(J'\).

### The specified acting group and source limits

For [C555 (3)](../../claims/Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) I checked the free ball permutations, truncation and reduction of the free algebra, and the two degree tests for the congruence kernel against [R499](Yin_R_A0499_v1.md#from-the-machine-to-c555-4) and [R497](Yin_R_A0497_v1.md#torsion-in-the-triangular-quotient).
The level-three integer test first forces a torsion matrix to have identity constant term, and a first nonzero correction would be multiplied by the power in its lowest degree.
The index is at most \(|{\rm GL}_3(\mathbb F_3)|\).
The application presupposes the stated exact model factoring through this marked quotient.

Truncated left concatenation multiplied by three sends a word \(u\) applied to the empty word to \(3^{|u|}u\) once \(n\ge |u|\).
Distinct words remain independent over the integers.
The representations are unital, hence preserve inverses, and detect each fixed nonidentity matrix eventually.
All positive-degree terms vanish modulo three.
The free factors embed at level three by [C377 v5](../../claims/Yin_C_A0377_v5.md#every-finite-rank-free-group-embeds-in-this-congruence-group) with [R304 v5](Yin_R_A0304_v5.md#general-prime-finding), and block sums allow any fixed finite product.
In size \(d\) the congruence layers are additive matrix spaces over \(\mathbb F_3\) and cubing increases the minimum valuation of the deviation from the identity by exactly one.
Powers prime to three preserve that valuation.
The compact open matrix ball is therefore torsion-free, three-adic analytic and pro-three.

I checked [JZ19, pp. 467–468](../../literature/pdf/JZ19.pdf#page=4), including Corollary 1.2(4), for the discrete group and finite support convention.
Inverting the group basis and transposing matrix indices converts left convolution to the right action with inverted group labels and preserves the summed trace.
The image groups inherit integer ranks and are residually finite by congruence reduction.
For each finite marking all relations persist and each nonrelation survives eventually.
Thus [C476, part 3](../../claims/Yin_C_A0476_v1.md#statement), with [R418](Yin_R_A0418_v1.md#marked-convergence-and-the-atiyah-implications), gives convergence for fixed complex word matrices with the common determinant constant zero.
The limit rank is integral, and every matrix is covered by a finite support subgroup.

I checked [ES05, arXiv v2, pp. 16–18](../../literature/pdf/ES05.pdf#page=16) through Theorem 5 for both determinant applications.
For an integral matrix \(B\), taking \(A=B^*B\) gives \(\Delta=(B^*B)^2\) in Proposition 6.1(b).
The logarithm excluding zero is then four times that for \(B\), with normalization by the number of sites alone.
For attribution, [ES05, p. 3](../../literature/pdf/ES05.pdf#page=3) records the sofic closure properties used in the direct finite constructions.
For \(s(1)=1\) the section cancellation follows the convention of [C377 v4 (G10)–(G12)](../../claims/Yin_C_A0377_v4.md#a-wreath-embedding-with-a-fixed-action-convention) with section \(q\mapsto s(q^{-1})^{-1}\) and \(q=(\bar y m)^{-1}\).
I also checked [Dey, Theorem (7.1), p. 77](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D933A4C622D046820325AAF1102BFCB3/S204061850003522Xa.pdf/schreier_systems_in_free_products.pdf#page=17) for the established residual finiteness of the free product of the two residually finite factors.
Dey attributes this result to Gruenberg, and C557 supplies its own separating permutations.

I found no unsupported external premise or unresolved source identification for the deductions above.
I accept the stated external theorems at the checked applications without an independent audit of their complete proofs.
The underlying decomposition and repair results retain the inspection limits of R500.
This finding gives no integral rank assertion for the entire detecting quotient and no completion decision for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0557_v1.md#decision-initial) | The open decision of 2026-12-14T04:01 UTC and its precise inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0557_v1.md#statement) | Algorithm, both implications, all finite powers, index bound and specified acting group. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0557_v1.md#argument) | Whole proof through (1)–(10), including transport, the finite tables, the graph, extra factors and the restriction to the image. |
| [Finding](#finding) | [C556](../../claims/Yin_C_A0556_v1.md#statement) | Simultaneous center identities, inclusions, conjugation and commutator test at the indicated subgroup images. |
| [Finding](#finding) | [R500](Yin_R_A0500_v1.md#finding) | Independent coverage of the unchanged C556 v1 proof and its source limits. |
| [Finding](#finding) | [C553](../../claims/Yin_C_A0553_v1.md#comparing-the-orders-and-recovering-the-coloring) | Threshold comparison, recovery from subsets and restriction of permutations using (4). |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 at size three over the integers. |
| [Finding](#finding) | [Sha99](../../literature/pdf/Sha99.pdf#page=9) | Theorem 2.1 for the standard and dual integral planes. |
| [Finding](#finding) | [Normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | DW13 v3, pp. 22–25, vertex embedding and both orientations, including successive loops. |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Rational representations, faithful kernel detection and diagonal factors for every vertex power. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 2–3, finite-index inclusions, stabilizers, edge rank closedness and the additive nullity group. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Direct factor in (2) with the full coefficient group and trivial amenable subgroup. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | The specified acting group in (3), finite quotients, congruence kernel and index. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) | Level three, compact analytic group and valuation argument in every matrix size. |
| [Finding](#finding) | [Free factors](../../claims/Yin_C_A0377_v5.md#every-finite-rank-free-group-embeds-in-this-congruence-group) | Integer unipotents and embeddings in the level-three group. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the discrete groups and their torsion-free subgroups. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 3 for image groups on each finite marking with constant zero. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 with the kernel omitted on sofic groups, including the needed powers. |
| [Finding](#finding) | [C554](../../claims/Yin_C_A0554_v1.md#a-sofic-group-with-a-commuting-letter) | Precedent for the finite tables and the Følner argument. |
| [Finding](#finding) | [Level three](../../claims/Yin_C_A0554_v1.md#the-index-contributed-by-the-triangular-part) | Integer congruence calculation for torsion-freeness of the linear factor. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | Amenable action convention and the quotient class containing finite groups. |
