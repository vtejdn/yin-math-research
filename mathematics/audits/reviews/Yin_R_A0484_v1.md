---
author: Yin
---

# Independent review of nonconstant central dimensions and free product descent

## Finding

At 2026-12-14T01:58 UTC I independently reviewed for Yin the [open C541 v1](../../claims/Yin_C_A0541_v1.md#decision-initial) dated 2026-12-14T01:53 UTC, with unfiltered Git blob `3934b6bcd7697f3aa9a2f2d4a48c6adb73c07340`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator, hash and review scope without development dialogue, defenses or prior findings on the candidate.
I formed my findings from the statement, argument, original questions and mathematical inputs before consulting the project reviews of those inputs.

**The whole argument establishes the stated implications and the example with torsion.**
The obstruction in (1) is variation of the center-valued dimension, which a constant nonintegral dimension cannot supply.
Existence of (1) on a torsion-free group, complete deletion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) and individual determinant class in [A0006](../../tasks/Yin_T_A0006_v2.md#contract) remain undecided by this argument.

### Uniform separation

Failure of the degree bound produces the sequence in the proof, with each small-rank set nonempty since otherwise the constant polynomial one would separate.
For each fixed polynomial over the scalar ultraproduct, failure of vanishing on a set of indices in the ultrafilter would give a single violating sequence of points.
Hence every polynomial vanishing on \(Y\) vanishes at \(z\).
Removing the other finitely many components gives a relatively open subset dense in the chosen component, so evaluations from \(Y\cap V\) span the dual of every \(L_j\).

The local ring at \(z\) contains the coordinate ring injectively since the latter is a domain.
Krull intersection and finite dimensionality give a terminating filtration on the chosen polynomial space even at a singular point.
In every grade one can lift a basis for the smaller space within \(L_n\) and then extend it in \(L_{n+l}\).
For the column of a lift \(u\) of order \(k\), the difference \(x^\alpha u-z^\alpha u\) has order at least \(k+1\).
Thus the same output rows give lower triangular matrices for all the multiplications.
Only finitely many scalar equalities and the nonvanishing evaluation determinant have to hold simultaneously at an index \(i\).

After multiplication by the output evaluation matrix the operator matrix factors through the block diagonal matrix of evaluations of \(A_i\).
Its rank is at most \(a_{n+l}r\) with the sum trace.
On retaining the \(L_n\) output rows, successive projections of kernel columns onto their first input block cost at most the corresponding diagonal nullities, by polar decomposition.
This gives the lower bound \(a_n\operatorname{rk} A_i(z_i)\) even for unequal input and output sizes.
For \(l,r>0\), failure of (5) for every \(n\) would force \(a_{kl}\ge(1+\epsilon/r)^k\), contrary to polynomial growth.
For \(l=0\) or \(r=0\) the strict inequality already holds at \(n=0\).
No operator norms or operator ultraproducts enter the comparison.

### Free intersections

For the common kernel projection \(F:=X_i\wedge Y_j\), put \(Q:=s(E(F))\) for the entrywise scalar expectation.
Faithfulness gives \(F\le Q\).
After right compression of the two rows by \(Q\), their joint kernel projection is \(F+I-Q\).
Its expectation is invertible in the finite-dimensional base \(M_d(\mathbb C)\), including when \(Q=0\).
Expansion of centered alternating matrix products gives freeness over that base.
In C7 the two positive complements of the individual kernel projections annihilate this joint kernel, so both boundary shifts vanish by bimodularity and invertibility of its expectation.
The trace identity, multiplied by \(d\) to undo normalization, yields (7) at the image of \(Q\).
For any other plane the stacked rank is at most the sum of the two ranks, while the restricted common kernel has trace at most \(\operatorname{tr}(F)\).

The contraction minors suffice because every term of \(v\) using an index outside the image would give a contraction with a nonzero component there.
This includes \(k=1,d\).
A positive meet requires \(k>0\).
Rounding both ranks upwards loses at most \(\eta/4\) in total, so an off-diagonal witness survives the threshold \(k-\eta/2\).
A common nonzero solution of a list on the diagonal would still give a defect of at least \(\eta/4\) after both separation errors.
The sets contain zero and are cones, so separating homogeneous parts and using a basis in each degree gives a fixed finite set of coefficient slots on each side.

Over \(\mathbb C\), adjoining an inverse variable for each tested coordinate separately gives the coordinate-power criterion by clearing denominators.
If one power of each coordinate is present then every monomial of sufficiently high degree is in the ideal by counting exponents.
For homogeneous generators, surjectivity in that degree is tested by maximal minors, so absence of a common projective zero is open.
The finite union for existence is therefore closed.
Each of its finitely many defining polynomials expands into a finite sum of separated products on the two parameter lists.
One would give diagonal submatrices of arbitrarily large rank, contradicting this expansion.

### The group and the finite intervals

Each finite amalgam is a tree of groups with injective edge maps.
Killing the common central subgroup gives the stated free product, and the preimage of a factor is the corresponding vertex because the vertex already contains the kernel.
Conjugating a finite-order image into a factor and lifting the conjugator proves torsion-freeness when the vertices are torsion-free.
This also covers the trivial image, the increasing union and the shift extension by projection onto \(\mathbb Z\).
Conjugates of \(K_0\) contain all the central coordinates and generate the base.

In coordinates \(S^ju\), the shift changes height only, and the copy at site \(i\) reads \(i+j\).
The cocycle identity makes the left and right twisted translations commute and gives the same scalar at products of inverse pairs in either order.
The right orbit of the identity vector has dense linear span in the fiber space, proving faithfulness of the vector trace.
Disjoint sets of sites have free quotient syllables and hence free tracial algebras there.
The trace of a word in one set uses only the corresponding characters.
This also fixes the traces of its matrix supports by spectral calculus.
The countable central direct sum gives product Haar measure, and subgroup inclusions preserve the actual relative inverses and projections.
No centrality in \(W\) is needed.

In (8), \(e\) is a positive contraction even off the prescribed sites, so \(h\) is bounded and selfadjoint.
All the operations giving \(h\) preserve \(R_W\), and relative inversion gives \(P\) there as well.
On the prescribed word \(e\) is the identity at both cell endpoints and zero at all interior sites.
The factors \(1-e\) remove both couplings through an endpoint and the endpoint equation sets the value there to zero.
Thus the signed increments on all \(n+m\) edges have one common current and the total increment is \((n-m)v\).
For \(n=m\) pairing against the kernel vectors with arbitrary value \(v\) one step after the start detects every vector supported at that position.
Different cells are orthogonal.
For \(n\ne m\) the projection annihilates the entire interval.

### The boundary map

C131 v2 realizes inverse letters by invertible pencils with constant borders.
Consequently the only height change in \(M\) has constant coefficient \(B\) and reads the predecessor.
The first row gives \(L^{-1}\beta t\) on affiliated columns, so the last-coordinate image is exactly the right ideal of \(1-P\).
Passing its left support and the kernel projections through bounded spectral limits gives (10), with closure of the Hilbert space image.
This argument never transfers an inverse to the infinite height fiber.

With equal lengths, extension by zero satisfies the global equations because the exterior row is included.
The selected-position test and injectivity of \(L_\omega\) then kill all components.
With unequal lengths, the restrictions of global kernel vectors have dense last-coordinate image on \(I\) by (10).
The kernel projection of the interior rows is a finite matrix over \(M_\omega\), and the left support of its last-coordinate map is therefore the whole \(|I|\)-coordinate space.
Polar decomposition gives dimension at least \(|I|\).
The lost dimensions are bounded by \(|I|-b\) for the discarded coordinates, \(a\) at the first row and \(a\) just outside the interval.
This proves (12) in the unnormalized trace.

Every pair of sampled arrays has the required conditional law, with distinct sites sampled independently within the word.
The two extra symbols ensure the cell calculation but do not enter the finite matrix, so countably many full-measure conditions suffice.
The end variable of each run records exactly what the next first row needs.
Even for \(n=2\), when the selected position is the end variable, its last-entry restriction is fixed by the run type.
The first predecessor is zero and the exterior equation belongs to the zero-runs.
Coordinate images of the separate kernels are the full modules of their range supports by relative inversion.
Thus any common boundary admits both interior lifts in the joint affiliated algebra.
With boundary zero, each interior kernel has the same trace as at the corresponding diagonal pair, where extension by zero onto the other runs forces it to vanish.
This proves injectivity as well as surjectivity onto the meet.
Both marginal projections in size \(2ba\) depend only on their own array up to trace-preserving identification.
Thus (12) gives exactly the excluded pattern (6) with \(\eta:=b-2a>0\).

### From a central dimension to the two symbols

The difference of two projections has norm at most one, so convergence in rank gives trace norm convergence and preserves the Fourier pairings in the limit.
C417 supplies projection approximants by taking left supports.
C409 expresses their center-valued traces as differences of two kernel dimensions by taking the coordinate map on each central cut.
Thus one group-ring kernel has a nonzero coefficient in its center-valued dimension at some \(z\ne 1_G\).
Conversely such kernels are already over \(R_G\) by matrix regularity.
Square summability makes the class finite.
Adjoining one conjugator for each class member to the finite support preserves the full class and its average even if \(G\) is uncountable.

For left cosets \(uL\) of the centralizer in this smaller group, each diagonal block of an entry \(x\) is the subgroup expectation of \(u^{-1}xu\).
Its coefficient at \(z\) is the original coefficient at \(uzu^{-1}\).
Summing gives the class size times the nonzero average, with no division by the index.
The finite coset transitions generate \(L\), and \(z\) has infinite order.
Fourier transformation along \(\langle z\rangle\) therefore gives a bounded nonconstant fiber nullity \(f\).
Choose separated levels between its essential bounds and take \(l:=\lceil c\lambda\rceil\) when \(c(\mu-\lambda)>2\).

The two-vertex amalgam defining \(K\) has the same torsion-free preimage argument.
In its fibers each new letter is Haar and free from the preceding algebra by reduced quotient words.
A row of successive powers has rank one on every nonzero scalar input plane since one nonzero scalar polynomial has Haar-null zero set.
C7 consequently gives the C248 nullity drop by one down to zero, including exact equality at one.
On \(\ker T_\zeta\) the rank of the last row is the difference of the two nullities, so \(p\) has fiber trace zero on the low set and one on the high set.
Faithfulness gives the prescribed scalar operators there.
This works also for \(l=0\) and places \(p\) in the actual regular closure without requiring it to be rational.

### Recovery and limits

For the resulting finitely generated torsion-free \(W\), C131 v1 gives existential witnesses for \(P\) itself.
Indeed the tensor equality for the regular closure maps into \(U_W\otimes_{\mathbb CW}U_W\).
Clearing both outer factors gives the commutator with the stated sign by negating the balancing tensors.
I applied [C503 with its independent review](Yin_R_A0446_v1.md#finding) to the constant sequence \(W\) over \(\mathbb C\), with oracle the word problem of \(W\).
Its inclusion gives (3) with the jump bound, and parts 2–3 give the original oracle under individual omitted-zero determinant class on the whole torsion-free class.
These are existence statements.

Universal deletion excludes this \(W\), so every center-valued matrix dimension in question must be constant.
In C409 with both groups equal to \(G\), all central characters now read the same additive nullity group.
The grid criterion and scalar nilpotence comparison give \(d(G)=\iota(R_G)\) also when unbounded.
At finite denominator the rank gap makes \(R_G\) closed and semisimple Artinian.
Its central block projections are their own center-valued traces and hence trivial.
The one block has size \(d(G)\) by the trace group of its minimal projections, and C412 applies since its identity lies in \(D_G\).
I used [R393](Yin_R_A0393_v1.md#denominators-blocks-and-deletion) and [R359](Yin_R_A0359_v1.md#center-valued-comparison-and-the-three-questions) for these unchanged implications.
The determinant hypotheses of C451 enter only its separate proof of constancy.

For \(K=C_2\times J\) the central amalgam presentation gives exactly (4), including \(J\) trivial.
The bits commute with all the extra generators, so \(e\) is the start indicator and \(16h\) is integral by clearing the two factors with denominator four.
The positive square has the same kernel.
Independent disjoint pairs give starts unbounded in both directions almost surely.
Each successful cell of length \(2n\) contributes one in the sum of its diagonal entries, also for \(n=1\).
Stationarity and summation of nonnegative contributions give \(\sum_{n\ge1}2^{-2n-2}=1/12\), preserved by the subgroup inclusion.
For twelve copies the total nullity is one.
The free row is injective on that kernel and maps it onto one full affiliated coordinate by equality of the support traces.
Subtracting the matching kernel lift gives \(TB^{-1}T^*=\operatorname{lp}(T)\) as in C124.
Selfadjointness gives the asserted complement, and the leading Gram blocks are affiliated units so scalar elimination stays in the division closure.

### Source coverage

I found no missing substantive source input.
I checked the cited passages in Cohn, the Stacks Project, Diekert and Weiß, and Belinschi, Bercovici and Liu at the editions below.
For the latter I checked the trace and meet assertions with the [preprint corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
The middle resolvent factor on p. 7 uses \(X_j-b_j\) after the minus sign, and the initial and range supports of \(\beta_j^{1/2}\pi_{\ker(X_j-b_j)}\) have equal trace.
I accept the stated external inputs, including the recorded JZ19 ring facts, without a new audit of their foundations.
The C131 reviews are self-reviews and I checked the needed steps directly.
C128 and C177 supply earlier arguments whose extensions were checked above.
On a fiber where one symbol is the identity, the maps in C379 would annihilate every piece of its partition since the complementary symbol is zero.
Commutation in a tensor product does not supply the freeness used in (7).
I draw no priority conclusion from the reported search and make no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0541_v1.md#decision-initial) | Open candidate at the inspected hash, with all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0541_v1.md#statement) | All quantifiers in (1)–(4), the oracle bounds, universal implications and the family with torsion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0541_v1.md#argument) | Entire proof through (5)–(12), both group constructions, selection of characters, exact recovery and comparison. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#a-dominating-integer-rank) | Algebraic ultraproduct and lifting finitely many scalar identities. |
| [Finding](#finding) | [Cohn](../../literature/pdf/Coh06.pdf#page=562) | Appendix C, pp. 538–539, ultrafilter extension and Theorem C.1 for fields. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Provenance of interpolation on a dense set only. |
| [Finding](#finding) | [Noetherianity](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Finite type algebras over a field. |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b--algebra-20261002.pdf#page=121) | Version ed88ff78, Lemmas 31.1, 31.3 and 51.4, pp. 63–64 and 121, localization and Krull intersection. |
| [Finding](#finding) | [Weak Nullstellensatz](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Theorem 34.1(1), also checked on p. 68 of ed88ff78, applied over the complex numbers. |
| [Finding](#finding) | [C7](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) and maximization after matrix amplification of scalar freeness, for both uses. |
| [Finding](#finding) | [BBL21](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) | arXiv v2, pp. 6–8, Theorems 3.2 and 3.5(vii) at zero with invertible expected kernel. |
| [Finding](#finding) | [C377](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | The normal form input for finite trees of groups only. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | arXiv v3, pp. 23 and 25, Proposition 3.7, Corollary 3.9 and Remark 3.13(ii). |
| [Finding](#finding) | [C373](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of traces, supports and actual inverses. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Matrix regularity, support modules and relative inverses. |
| [Finding](#finding) | [C354](../../claims/Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character) | Twisted fiber traces, freeness and affiliated operations extended to the central direct sum. |
| [Finding](#finding) | [C173](../../claims/Yin_C_A0173_v1.md#kernel-on-two-consecutive-runs) | Signed increments, equal lengths and nonzero first interior coordinate. |
| [Finding](#finding) | [Integral scalar](../../claims/Yin_C_A0173_v1.md#statement) | Identification of the positive integral square in the binary subgroup. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Constant borders, positive shift letter only and scalar Gram pivots. |
| [Finding](#finding) | [C177](../../claims/Yin_C_A0177_v2.md#a-square-matrix-with-a-prescribed-last-coordinate-support) | Last-coordinate support, finite repetitions and coupling, with new tracial boundary argument checked here. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank limits of projections over the regular closure. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Coordinate dimension difference (7) on all central cuts. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Coset coefficient sum and consequences of constancy without determinant assumptions. |
| [Finding](#finding) | [Nilpotence](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) | Final application of the character grid criterion with trivial quotient. |
| [Finding](#finding) | [Block ranks](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Condition 2 implies condition 1 for a single simple block at finite denominator. |
| [Finding](#finding) | [C248](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | One free Haar row, including twisted fibers and the last step from one to zero. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#statement) | Regular-closure membership implies unrestricted witnesses for the same projection. |
| [Finding](#finding) | [C503](../../claims/Yin_C_A0503_v1.md#statement) | Parts 1–3 on the repeated marked group, with the jump bound and the conditional original oracle. |
| [Finding](#finding) | [C124](../../claims/Yin_C_A0124_v2.md#a-single-gram-inverse) | Gram identity for the selfadjoint matrix of total nullity one without a supplementary block. |
| [Finding](#finding) | [C379](../../claims/Yin_C_A0379_v3.md#statement) | Comparison only with the local condition on both symbols. |
