---
author: Yin
---

# Independent review of simultaneous rank maximization and free quotients

## Simultaneous ranks

At 2026-12-12T23:48 UTC I completed the mathematical inspection for Yin of the [working-tree candidate of 2026-12-12T23:43](../../claims/Yin_C_A0408_v1.md#decision-simultaneous-ranks).
I reviewed the whole [statement](../../claims/Yin_C_A0408_v1.md#statement) and [argument](../../claims/Yin_C_A0408_v1.md#argument), including the effective search, group applications and example.
I was a separate agent outside proof development and received the candidate, assignment and research objective without a draft, development discussion or defense.
I reconstructed the proof and reported initial findings before consulting the earlier review findings on its inputs.
I used their unchanged coverage only at the scopes indicated below.

The argument proves the stated assertions.
I read the inclusion in the comparison as a unital inclusion of the indicated \(*\)-algebras, preserving the involution as well as intertwining the automorphisms.
Simultaneous existence holds before taking rank quotients.
The uniqueness assertions use the indicated faithful quotients or the faithful ambient rank.

### Rank quotients and projections

Factoring \(A+B\) through \(A\oplus B\) and testing entries by coordinate maps give both the rank difference bound and the entrywise criterion for rank zero.
For \(a\) rectangular, factoring through either support and multiplying back by its relative inverse give equal ranks of \(a\) and both supports.
Taking adjoints interchanges the supports, and \(a^*a\) has the same kernel as \(a\) by applying positive definiteness to the column \(ax\).
Thus the ideal of elements of rank zero is invariant under the involution and the automorphisms.
After passage to the quotient the rank is well defined and faithful.
If a column \(x\) satisfies \(x^*x=0\) in the quotient, any lift has rank zero by the same rank identity upstairs, so positive definiteness descends in every size.
The relative inverse equations survive and identify actual relative inverses by uniqueness.
Consequently any quotient projection lifts by taking the left support of a lifted matrix, and left supports, joins by concatenation and meets by complementation commute with the quotient and with inclusions.

The range of \((I-P)Q\) on right columns is the summand complementary to \(P\) in \(P\vee Q\).
Its right support is \(Q-(P\wedge Q)\), since the kernel in \(Q\) is the intersection.
For orthogonal \(P,Q\), the row \([P,Q]\) has supports \(P+Q\) and \(P\oplus Q\).
This gives (5) and rank subtraction on any restricted domain.

In a faithful quotient with denominator \(b\), a nonzero principal subideal of smallest positive rank is simple, since any nonzero subideal contains a nonzero principal one.
Orthogonal subtraction splits off each chosen ideal and the unit has at most \(b\) such summands.
Left multiplication identifies the ring with the endomorphism ring of this finite sum of simple right modules.
In each simple matrix block invertible row and column changes reduce a rectangle to elementary pivots of equal weight.
For orthogonal central block identities \(c_i\) summing to one, the column of \(c_i I\) and the corresponding row factor \(A\) and \(\bigoplus_i c_i A\) through each other.
Hence block ranks add, and automorphisms carry elementary weights to equal weights on the same orbit.
One orbit fixes the normalized rank uniquely.
With several orbits each orbit identity has weight \(a/b\) with \(0<a<b\), so the corresponding normalized invariant rank on the original ring takes values in \(a^{-1}\mathbb Z\).

### Comparison with larger algebras

In the faithful case rank strictly increases on strict inclusions of projection images.
The lattice map \(W\mapsto W^\alpha\) preserves the two binary operations, and \(r(W^\alpha)=(k+1)r(W)\).
Restriction to this projection gives (6).
The join of the intersections with \(K\) lies in the intersection of \(K\) with the join, while the meets coincide.
Thus (5) gives supermodularity of both objectives.
On the small ring the finite rank grid gives attainment, and taking a meet with a maximizer of least rank proves its inclusion in every maximizer.
Distinct values of \(h_r\) differ by at least \(1/d\), whereas \(\epsilon n=1/(2d)\).
This proves uniqueness for the perturbed objective there.

For an arbitrary ambient projection \(W\), fix \(t\) off the finitely many crossings of the lines of possible trial ranks.
When there is more than one trial rank, let \(\delta>0\) be the gap from the winning line to the other lines.
Two trials within \(\delta/2\) of the supremum must have the winning rank.
If distinct, their meet and join have strictly lower and higher ranks, so their combined value drops, contradicting supermodularity.
This gives actual attainment and uniqueness, with the same optimizer throughout each intervening interval since the ordering within a rank is independent of \(t\).
The restricted argument for trials below \(L\) includes the singleton case.
The meet of the two optimizers is a restricted competitor and the join an unrestricted one.
Equality in both comparisons forces the restricted optimizer below the unrestricted one.
The endpoint values at zero are \(r(W)\) and \(r(L\wedge W)\) respectively, and both values at one vanish.
Integrating the negative slopes yields (7).

Changing a block sign preserves the objective on a block sum and forces the unique optimizer to have zero off-diagonal blocks over \(\mathbb Q\).
The separate optimizations then add.
Invariance in both algebras similarly transports the optimizer by each \(\alpha_i\).
Only finitely many exceptional parameters occur in this application.
Applying (7) to \(W^\alpha\) and \(K\) bounds both ambient objectives by averages of the corresponding small-ring objectives, including the exact rank term in the penalty.
For an ambient \(h_r\)-maximizer \(W\), \(P\wedge W\) still maximizes \(h_r\).
Maximality of \(f_r(P)\) forces \(r(P\wedge W)\ge r(P)\), hence \(P\le W\) under faithfulness.
Without faithfulness the ambient ideal of rank zero intersects the small ring in its ideal of rank zero.
Projection lifting on both sides gives the claimed comparison, without a grid on the ambient ring.

### Compactness and simultaneous selection

The matrix sizes bound each coordinate by the smaller dimension.
For each fixed denominator, the axioms and invariance are closed finite-coordinate constraints in a product of finite discrete sets.
Taking a finite union gives compactness of \(\mathcal K_j\), also for uncountable \(E\).
The success set of \(P\) is closed by the inequalities against individual trials.
If failing ranks accumulated at a success \(r\), their intersections with neighborhoods of \(r\) would generate a proper filter on the failing set.
In the resulting ultraproduct of faithful quotients, finite identities and each finite implication expressing positive definiteness pass coordinatewise.
Every nonzero element has rank at least \(1/d\) on a set in the ultrafilter, so the induced rank is faithful on the algebraic ultraproduct.
For every fixed matrix its diagonal image has rank exactly its value at \(r\), since that coordinate takes finitely many values.
The kernel of the diagonal map is therefore \(I_r\).
Projection lifting makes the image of \(P\) optimal in the diagonal copy of \(E_r\), and the comparison just verified preserves this in the ultraproduct.
One objective fails on a set in the ultrafilter, and a better projection there, extended by zero elsewhere, gives a strict improvement in the product because only finitely many differences occur.
This proves openness.

Keep the original penalty throughout induction.
For each \(j\), a rank in \(\mathcal K_j\) with several orbits is a convex combination of invariant ranks in \(\mathcal K_{j-1}\), so all comparisons already hold there.
The bad set is therefore compact and consists of single-orbit quotients.
Fix a bad \(r\), a lifted successful \(Q\) there, and \(L\) as in the claim.
If \(I_s\subseteq I_r\) for \(s\in L\), the map \(E_s\to E_r\) retains exactly one orbit of blocks.
A proper quotient would give its normalized rank a denominator below \(j\), making \(P\) successful at \(r\).
Equality of ideals forces \(s=r\) by uniqueness, but \(r\notin L\).
Thus the image of \(I_s\) in \(E_r\) is a nonzero invariant ideal, hence the whole ring.

For each \(s\in L\) a lift of the identity at \(r\) in \(I_s\) has left support equal to one at \(r\) and zero on an open neighborhood of \(s\).
The meet from a finite cover is still one at \(r\) and vanishes on \(L\), with the empty meet interpreted as one.
Where this projection \(e\) survives, \(P\) fails and \(Q\) succeeds.
In each such quotient the automorphic translates of \(e\) generate the whole two-sided ideal.
Writing the identity as a finite sum of \(a\alpha_g(e)b\) in that quotient shows that the left supports of \(a\alpha_g(e)\) span the unit there.
Lift the coefficients and use openness of rank one for their join.
The surviving set is compact because the rank coordinates are finite, so a finite combined join suffices.
Where \(e\) vanishes, invariance makes all those translates vanish too.
This gives the required selector \(e'\) with values zero and one throughout \(\mathcal K_j\).
It need not be central upstairs.
Taking the left support of the displayed mixture therefore chooses exactly \(Q\) or the current projection in each faithful quotient.
A finite cover of the initial bad set suffices even with overlaps, since each switch chooses a successful projection wherever it acts.
The induction also covers empty rank spaces.

### Uniform expressions and effective search

The subalgebra generated under the specified operations by a finite tuple is countable and closed under relative inversion and both directions of all the automorphisms.
Representatives on countable sets therefore suffice for the universal product.
The term subring inherits positive definiteness and the relative inverse equations, and its projections have finite scalar terms as entries.
On concrete evaluation, pullback preserves normalization, the grid and invariance.
The kernel of evaluation followed by the concrete rank quotient is precisely the pulled-back zero ideal.
Projection lifting and comparison inside the concrete faithful quotient give optimality against every trial there.
The projection identities hold universally before quotienting.

For each candidate the projection failures require no rank and the two strict improvements use one denominator at a time.
All possible denominators occur among \(1,\ldots,d\), since \(r(1)=1\).
Each individual condition refers to finitely many Boolean or finite-grid choices.
A global assignment gives the term quotient by its congruence, with a well-defined matrix rank in the inequality tests.
The relative inverse equations ensure regularity and the finite column implications ensure positive definiteness.
Conversely an actual failure interprets all terms, including the competing projection if present.
The zero ring, if admitted, has no normalized rank and cannot violate a projection identity.
Compactness thus supplies a finite unsatisfiable set for every impossible failure.
Testing larger finite prefixes for more candidates in parallel eventually clears every failure for a correct candidate, whose existence was proved independently of this search.
No ability to decide the full universal theory, compute specific ranks or solve a group word problem enters.
I checked a termination proof, with no numerical or runtime claim.

### Central ranks and the free quotient

For every central projection \(e\in Z\), pairing with \(e\) gives the ordinary trace on that cut, with the original scale.
These pairings determine the value in \(Z\) and its order by the spectral projections of selfadjoint differences.
They establish traciality, agreement on \(M_H\) and invariance under the lifts.
For affiliated matrices one cuts the support projections.
Polar decomposition identifies initial and final dimensions on every cut.
For an upper triangular block matrix, projecting the image module to the lower output gives the image of the second diagonal block, and its kernel contains the first diagonal image.
Rank subtraction gives the triangular lower bound, and the product and direct sum rules follow from inclusion of ranges, inclusion of kernels and orthogonal sums.
Thus each character gives a Sylvester rank even when it is nonnormal.

I checked the [finite systems](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [dimension difference](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with the independent coverage of [R172 v2](Yin_R_A0172_v2.md#whole-finding) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
In the graph of a relative inverse, \(y=x^*w\) places \(y\) on the initial support and \(x^*(xy-v)=0\) forces \(xy=\operatorname{lp}(x)v\).
This characterizes \(y\), even if \(w\) is nonunique.
The finite recursion needs no countability, as proved in C399 v4 beyond the countable statement of C158 v2.
On each central cut the coordinate map onto the desired projection module has kernel precisely the hidden solutions, giving the difference of the two nullities, including zero hidden coordinates.
Conversely every group-ring kernel projection is over the regular closure.
Hence the hypothesis places every character rank on \(R_H\) on the same \(1/d\) grid by taking left supports.
It imposes no such bound on scalar traces or on the ambient \(U_H\).

I checked the [translation construction](../../claims/Yin_C_A0397_v1.md#graph-of-the-free-translations) and [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) at the scopes of [R339](Yin_R_A0339_v1.md#strict-free-rank) and [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
The inclusion is amplification on right cosets, preserving supports and traces and reflecting units.
In the affiliated ring the common left factor has inverse \(I_m+YY^*\) and bounds the new row in norm by \(1/2\).
It preserves right kernel modules and thus kernel projections of the pencil and all restricted rows.
The adaptation to a normal \(H\) uses the enlarged semidirect product.
The substitutions \(v_i=h_i u_i\) and \(u_i=h_i^{-1}v_i\) are inverse changes of free basis, with the \(h_i\) acting trivially on \(H\).
The resulting two factors are free over \(H\).
The rows have input size \((k+1)n\) and output sizes \(m,kn\).
The second forces \(z_i=v_i z_0\) and the first then gives \(Xz_0=0\).
The normalized column is an isometry.
Killing the old free letters and \(H\) sends \(v_iGv_j^{-1}\) to \(h_i h_j^{-1}\ne1\) for \(i\ne j\), including index zero.
Thus the off-diagonal expectations vanish by Fourier support.
The diagonal ones are the transported expectations divided by \(k+1\), giving support \(Q^\alpha\).

I used [C7 v13 (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) and [R20 v13](Yin_R_A0020_v13.md#whole-finding) for this possibly diffuse base.
The matrix amplification is free over the matrix base by entrywise expansion.
Restriction to the expected support adds its complement to the joint kernel on the full domain.
For the resulting full expected support, adjoining the base cut \(1_{[0,t)}\) of the expectation to both individual kernel projections makes the new expected meet at least \(tI/2\).
The bounded-inverse projection identity then makes the enlarged join full, and the trace loss tends to zero by normality.
This is the step needed beyond the constant base in C397.

For any \(W\) the first restricted rank is the coefficient rank by the commuting diagonal right unitary.
The second is \(k\operatorname{tr}W\) because the last \(k\) coordinates already fill their target projections and \(v_iW=\alpha_i(W)v_i\).
Subtracting gives (8) with equality at \(Q\).
In fact \(XW=YW^\alpha (u_i I_n)_i\), with the last factor a column.
Writing \(p=\pi_{\ker X}\), this yields
\[
  \operatorname{tr}p\ \ge\ \operatorname{tr}(p\wedge W)
  =\operatorname{tr}W-\operatorname{rk}_G(XW)
  \ \ge\ \operatorname{tr}W-\operatorname{rk}_H(YW^\alpha).
\]
At a maximizer faithfulness forces \(p\le W\), hence \(Q\le W\) by complementary compression and faithfulness of the expectation.
For coefficients over \(R_H\), the common \(P\) maximizes both objectives over all ambient trials for every character, so the two inequalities hold in \(Z\) and then in scalar trace.
Now \(Q\le P\), and the penalty gives \(\operatorname{tr}P\le\operatorname{tr}Q\), forcing equality of projections.
The same displayed bound on \(e\) and \(1-e\) must be sharp on both at \(P\), since the gaps sum to zero.
This proves (4) without interchanging a character with a limit.

### Matrices, closures and the example

Lifting the free generators gives a splitting for any free quotient.
For a general finite matrix the extra suffix equations determine all added columns, including \(z_{u_i^{-1}w}=u_i^{-1}z_w\).
Projection onto the original input has a bounded inverse on the kernels and commutes with the central cuts.
Only finitely many basis letters occur, and passage to the larger group preserves these kernel dimensions and the subgroup expectation.
The empty alphabet reduces directly to \(H\).
For a coordinate map \(J\), \(p\le Q\) gives \(\operatorname{lp}(Jp)\le\operatorname{lp}(JQ)\).
Conversely an \(H\)-projection \(B\) above the first support gives \(p\le\pi_{\ker((I-B)J)}\), hence the same inclusion for \(Q\).
This proves minimality of the second support and transfers it through both the suffix system and the regular-closure graph system.
The latter uses affiliated module images, so no closed Hilbert image is required.

The two terms on the right of (4) are dimensions over \(R_H\), yielding the forward containment of groups, and subgroup inclusion gives the reverse one.
Applying the trace gives the scalar equality.
Integer combinations retain the same character grid, so the spectral hypothesis propagates with \(d\) at each allowed step.
For \(x\in R_G\cap U_H\) its graph projection is fixed by expectation and has first column \((a,xa)^{\mathsf T}\), \(a=(1+x^*x)^{-1}\).
Both entries are now over \(R_H\), and \(a\) is an affiliated unit, giving \(x\in R_H\).
For \(Xy=0\) the left support of \(y\) is an \(H\)-projection killed by \(X\).
Thus the largest such projection \(q=I-s(\mathbb E_H(I-\pi_{\ker X}))\) fixes \(y\).
Balancing gives \(\sum_i x_i\otimes y_i=\sum_{i,j}x_iq_{ij}\otimes y_j=0\), proving injectivity on every finite tensor sum.

In the one-vertex graph both incidences are \(H\), identified by the given automorphism of \(R_H\).
The evaluated graph ring contains \(\mathbb CG\) and is contained in \(R_G\), giving exactly \(R_G\) after regular closure.
The support result verifies (H) on every finite projection over this ring.
I checked [C398, parts 1–3](../../claims/Yin_C_A0398_v1.md#conclusions) with the unchanged [whole independent review](Yin_R_A0340_v1.md#whole-finding).
This gives injective evaluation, both localizations, division closure of the graph image, factorizations, rank and projective conclusions, both \(K_0\) surjections and the higher Tor vanishing for the indicated modules, also for infinitely many loops.
No division-ring hypothesis from part 4 enters.
If \(R_H=D_H\), all graph generators belong to \(D_G\) by preservation of actual inverses, forcing \(R_G=D_G\).

The initial C131 decision selected self-review.
I checked its [equivalence](../../claims/Yin_C_A0131_v1.md#statement) and the [later independent inspection](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
Epicity and the regular-ring dominion give the tensor equalizer for \(R_G\).
Balancing words telescopes into generator differences, with inverse letters obtained by putting inverses on both adjacent legs and negating.
Simultaneous outer denominators for the two finite lists, each including \(u\), turn these tensors into bounded legs.
The map \(v\otimes w\mapsto(\xi\mapsto v\tau(w\xi))\) converts the differences into commutators with right multiplication, with the negated tuple giving \(sP_e b-aP_e t\).
In reverse, finite-rank operators give algebraic tensors in two \(L^2\) legs and cancellation of the outer units after balancing gives the equality for the same \(u\).
Thus for every finite generating marking the witnesses are existential for each affiliated \(u\), including unbounded \(u\).

In the example, \(s\) permutes the free basis while fixing \(A\), and the assignment for \(t\) squares to the identity because all \(a_i\) are central involutions.
Conjugation by powers of \(s\) produces all \(b_i\) and the commutators with \(t\) produce all \(a_i\).
The finite character blocks have scalar weights \(1/|A_0|\) and integer free ranks, giving integer spectrum over \(Z=\mathcal N(A)\).
Adding the complementary identity and cutting back realizes each corner inversion in \(D_H\), so the directed union of these products of free-group division rings lies in \(D_H\).
It is closed under adjoints and regular and contains \(\mathbb CH\), so it contains \(R_H\).
The averaging projections have traces \(2^{-l}\) for all finite ranks \(l\) of \(A_0\) and occur as kernels of their complements.
These lower and upper bounds give exactly \(\mathbb Z[1/2]\) for both groups.
The central involutions persist in the semidirect product.

### Source completeness and limits

I found adequate evidence for the inputs at the scopes used.
I checked the following primary passages against the proof, accepting the stated foundational results without a new audit of their full proofs.

* [JZ19, journal pp. 476–477](../../literature/pdf/JZ19.pdf#page=13), [pp. 479–480](../../literature/pdf/JZ19.pdf#page=16), [p. 482](../../literature/pdf/JZ19.pdf#page=19) and [p. 491](../../literature/pdf/JZ19.pdf#page=28) give the splitting, support, closure, rank and equalizer interfaces in Propositions 3.1, 3.2, 3.4, 4.2 and 6.1 and §5.1.
  The involution converts the left splitting statement to right columns.
  The group example of §3.2 uses countability.
  Here the [AP18 author draft, Theorem 7.2.8, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) gives closed affiliated operations for a general tracial von Neumann algebra, and polar decomposition with the reciprocal on the support gives the relative inverse.
* [Hor89, Theorem 2.1.4, p. 17](../../literature/pdf/Hor89.pdf#page=25) applies to arbitrary products of the finite discrete coordinate spaces and to the countable product used for the search.
  [Coh06, Appendix C, pp. 538–539](../../literature/pdf/Coh06.pdf#page=562) gives extension of a proper filter and the algebraic ultraproduct convention.
  The rank and strict improvement arguments were checked directly.
* [KLS17, Definition 2.1, p. 664](../../literature/pdf/KLS17.pdf#page=6) supplies the central trace convention with the unnormalized matrix sum.
  [AP18, Theorem 9.1.2 and Remark 9.1.3, p. 140](../../literature/pdf/AP18.pdf#page=146) give the faithful expectation and trace pairing for arbitrary von Neumann subalgebras in the tracial setting.
  [Bla06, author revision of 8 February 2017, II.2.1.2 and II.2.2.2, pp. 61–62](../../literature/pdf/Bla06--author-2017.pdf#page=69) identify the spectrum by characters of a unital commutative Banach algebra and establish preservation of the involution in the \(C^*\) case.
  Thus the tests detect positivity in \(Z\).
  No lattice or group classification from KLS17 is needed.
* I checked [BBL21, arXiv v2, Theorems 3.2 and 3.5(vii), pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) with the [recorded corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
  At zero use the complements of the two individual kernel projections and normalize the amplified trace.
  The shifted kernels contain the meet, so bimodularity and the invertible expected meet force both shifts to vanish.
  The trace sum follows from (iv) and (v) by transporting each kernel by \(\beta_j^{1/2}\), avoiding the misprinted second shift in Remark 3.3.
  In the factorization on p. 7 the middle factor must read \(f_j-\beta_j^{-1/2}(X_j-b_j)\beta_j^{-1/2}\), correcting the printed sign to agree with the limit above it.
* For the example I reused the [Lin93 Theorem 1.3 inspection](../literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) at the finite free subgroups with trivial quotient.
  A division subring of the actual affiliated ring containing the group algebra suffices by inverse closure and Gaussian elimination.
  I did not recheck the 1993 original or use a finite-rank criterion for an infinite free marking.

I read [FSG23, arXiv v1, pp. 3–4](../../literature/pdf/FSG23--arxiv-v1.pdf#page=3) and [§2.1, pp. 8–9](../../literature/pdf/FSG23--arxiv-v1.pdf#page=8), including the rendered formulas on pp. 8–9.
For the usual complex involution and identity automorphisms, the row image is \(\sum_iY_i\operatorname{im}W\).
Equation (2.3) minimizes \(n-h_r(W)\) and p. 4 discusses uniqueness of the smallest optimizer.
The conflicting input and output labels for \(L,R\) around Definition 2.2 on p. 9 are immaterial to this direct comparison.
Neither the conversion through pairs nor the scaling algorithm is used.
I also checked [JZLA20, arXiv v4, Proposition 6.5, pp. 31–32](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=31).
The comparison takes \(K=\mathbb C\), a torsion-free normal subgroup satisfying strong Atiyah and a free, hence locally indicable, quotient.
Neither comparison is a premise for the selection or the transfer theorem.

This review establishes no priority claim.
With \(Z=\mathbb C\) and \(d=1\) the rank conclusion transfers integrality from the kernel.
It does not settle [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0002](../../tasks/Yin_T_A0002_v1.md#contract) for arbitrary torsion-free groups, or [A0003](../../tasks/Yin_T_A0003_v3.md#contract) under torsion-freeness alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Simultaneous ranks](#simultaneous-ranks) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Simultaneous ranks](#simultaneous-ranks) | [Statement](../../claims/Yin_C_A0408_v1.md#statement) | Both objectives, every indicated rank and extension, uniform effective terms, (2)–(4), iteration, localization and finite-rank consequences. |
| [Simultaneous ranks](#simultaneous-ranks) | [Argument](../../claims/Yin_C_A0408_v1.md#argument) | Entire proof including (5)–(8), rank quotients, compactness, selectors, termination, central cuts, all matrix reductions, closures and the example. |
| [Simultaneous ranks](#simultaneous-ranks) | [Rank conventions](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Sylvester axioms, rank bounds, regular dominion and epicity. |
| [Simultaneous ranks](#simultaneous-ranks) | [Regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definiteness, rectangular supports, relative inverses and their algebraic closure. |
| [Simultaneous ranks](#simultaneous-ranks) | [Filtrations](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension differences and recovery by supports, with extension of the comparison proof to abstract ranks checked here. |
| [Simultaneous ranks](#simultaneous-ranks) | [Center-valued trace](../literature/KLS17/Yin_U001.md#center-valued-trace-and-dimension) | Unnormalized dimensions, with the smaller center and the character ranks checked here. |
| [Simultaneous ranks](#simultaneous-ranks) | [Two-row formula](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) for arbitrary amalgamating base, possibly different output sizes and unrestricted expected support. |
| [Simultaneous ranks](#simultaneous-ranks) | [Free translations](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Common left regularization and translated kernel column, with the normal coefficient group adaptation checked here. |
| [Simultaneous ranks](#simultaneous-ranks) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right cosets, traces, actual affiliated inverses, kernels and inclusion of division closures. |
| [Simultaneous ranks](#simultaneous-ranks) | [Graph equations](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse recursion, coordinate images and expected supports with the cardinality extension in C399 v4. |
| [Simultaneous ranks](#simultaneous-ranks) | [Localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Hypothesis (H) on all incidences and projections, conclusions 1–3 and division closure of the graph image. |
| [Simultaneous ranks](#simultaneous-ranks) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Both directions for all affiliated inputs on any finite marking when the closures coincide. |
| [Simultaneous ranks](#simultaneous-ranks) | [Free groups](../literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) | Actual free-group division rings and integer matrix ranks on finite subalphabets. |
| [Simultaneous ranks](#simultaneous-ranks) | [Shrunk subspaces](../../literature/pdf/FSG23--arxiv-v1.pdf#page=8) | Objective (2.3) and the smallest optimizer only. |
| [Simultaneous ranks](#simultaneous-ranks) | [Locally indicable quotient](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Comparison with Proposition 6.5 for the complex integral torsion-free case. |
| [Simultaneous ranks](#simultaneous-ranks) | [Product compactness](../../literature/pdf/Hor89.pdf#page=25) | Theorem 2.1.4 for products of finite discrete choices. |
| [Simultaneous ranks](#simultaneous-ranks) | [Ultrafilters](../../literature/pdf/Coh06.pdf#page=562) | Appendix C for extension of a proper filter and the ring quotient. |
| [Simultaneous ranks](#simultaneous-ranks) | [Affiliated operations](../../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 for tracial von Neumann algebras. |
| [Simultaneous ranks](#simultaneous-ranks) | [Expectations](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3 for trace-preserving expectation and pairing. |
| [Simultaneous ranks](#simultaneous-ranks) | [Characters](../../literature/pdf/Bla06--author-2017.pdf#page=69) | II.2.1.2 and II.2.2.2 for spectra and preservation of the involution. |
