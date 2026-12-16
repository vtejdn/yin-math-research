---
author: Yin
---

# Independent review of the lamp groups for the modular inverse test

## Finding

At 2026-12-16T03:40 UTC I independently reviewed for Yin the entire [C739 v1 proposal](../../claims/Yin_C_A0739_v1.md#decision-initial) at Git blob `aebee46ce9ecdd84ad6a48f0e726447a1339f3ad`.
I worked in a separate agent context and took no part in development.
I formed my initial findings from the fixed proposal, the relevant contracts of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), the rules and the necessary mathematical inputs before consulting prior independent findings and checking the originals below.
No development dialogue, drafts, strategy discussions or author defenses entered the review.

The proof establishes parts 1–4, including stable finiteness equivalence over each field, and the finite certificate under its additional premise.
In particular (4) uses only the single extension hypothesis with the trivial stabilizer available.
The converse implication from a completed zero uses \(D(G)\).
The separation in part 4 still requires a base satisfying the stable finiteness hypothesis and failing to admit the specified family.
The logarithmic tests do not establish divergence for a single matrix or along a sequence with uniformly bounded coefficient norm.
I found no unresolved mathematical dependency and make no Task completion assessment.

### Lamps and disjoint sites

The introductory observation about augmentation already holds on the free abelian lamp group.
A minor surviving augmentation and reduction is a nonzero Laurent polynomial on finitely many coordinates.
The corresponding square submatrix of size \(s\) is injective on finitely supported complex columns by its adjugate.
On inputs in a finite box \(F\) this gives \(s|F|\) independent outputs supported in \(TF\), where \(T\) is the union of the entry supports.
The range projection compressed to \(TF\) has trace at least this dimension and exactly \(|TF|\) times the regular rank of the submatrix.
Growing the boxes gives the regular upper bound on the augmentation rank, even though augmentation kills the differences.

The matrix lamp reduces into finite groups away from \(p\), and avoiding the nonzero numerator of an entry of \(D-I\) separates \(D\) from the identity.
Its diagonal generator reduces to the identity modulo \(l\) since \(p\) is a unit there and \(p^b\equiv1\bmod l\).
In the expansion of \(D^l-I\), the terms of degrees \(2,\ldots,l-1\) have valuation at least \(2j+1\), and \(lj\ge j+2\) for the last term.
Thus valuation \(j+1\) occurs, while for a different prime exponent the linear term alone has valuation \(j\).
Any nontrivial finite order would yield a prime order on taking a power.
Projection to a torsion-free \(G\) reduces the same question in \(W\) to its torsion-free direct sum.

In (i) use \(H/L\subseteq G/L\) in each of the chosen copies.
In the infinite regular case the finitely many cocycles generate a finite \(L_0\) by local finiteness, and \(g h_x L_0=h_{gx}L_0\) gives the transport.
For each fixed translate the sets are disjoint by their original distinct \(L\)-cosets, and every prior finite union forbids only finitely many further translates.
No simultaneous choice of sites across different tests is needed.

For finite \(G\) in (ii), the normalized field rank satisfies (2) by the minor criterion on the integral convolution matrix.
On restriction to \(H\) the normalization is \(1/|H|\) by decomposition into right cosets.
Write \(d\) for the ordinary rank on \(H\) of an input matrix with \(n\) columns.
For a right-invariant subspace, a set of coordinates inducing an isomorphism still does so after right translation.
The mean size of its intersection with the coordinates over \(s\) left \(L\)-cosets is \(s/[H:L]\) times the dimension, by transitivity within each scalar component.
Each intersection bounds the dimension supported there from above and the projection dimension from below.
The kernel supported over \(F\) thus has dimension at most \(|F|(n|H|-d)/[H:L]\).
The image of those inputs is supported over \(E\) and has dimension at most \(|E|d/[H:L]\).
Identifying each coset by its representative and dividing by \(|L|\) gives (3), including when \(p\) divides \(|H|\).

### The integral blocks and the row limit

In the matrix lamp the elementary commutator follows by multiplying matrix units.
With the ratio at a single chosen site the pairs of directions \((12,23)\) and \((31,12)\) give \(13,32\) at level \(l^2\).
Using \((13,32),(21,13),(32,21)\) with one level-\(l\) factor gives \(12,23,31\) at level \(l^3\), then \((23,31)\) gives \(21\) at level \(l^4\).
All these operations stay in the normal closure because one input already lies there.
After powering to a common level \(l^4\), the \(l^4\)-th power of each generator is a commutator of two generators via the third index.
Since \(p\nmid l\), a map to \(C_p\) kills them all.
In the cyclic case the ratio has order exactly \(l\).

For the integral augmentation ideal \(I\) of either subgroup, \(b\mapsto 1-b\) surjects additively onto \(I/(I^2+pI)\), which must therefore vanish.
Writing the right factors of \(I^2\) in the left generators gives [C591 v2 (9)](../../claims/Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) regardless of whether the subgroup is infinite.
The kernel of the column consists of vectors constant on its subgroup orbits.
This gives kernel trace zero for the infinite matrix subgroup and \(1/l\) by averaging in the cyclic case.
Since \(P_i y_i=0\), the closure of the column image lies in the kernel of \(P_i\), giving the bound \(d-c\).
On disjoint sets the tensor product of range projections has the product trace and projects onto the range closure by density of elementary tensors.
Right coset decomposition preserves that trace in \(W\).
This proves the regular cost in (5), and [C738 part 1](../../claims/Yin_C_A0738_v1.md#the-identity-comparison-on-one-group) transfers it to one rank on \(kW\).

The difference of the ratio from the identity is \(a_i w_{y,i}^{-1}\).
Expanding products, inverses and conjugates therefore puts every reduced augmentation entry in the two-sided ideal generated by \(a_i\).
For a fixed pair the site pattern repeats, so the same integral equations and expansions work after relabeling.
Expanding \(I_h-\bar P\) by telescoping the tensor factors gives the bound \(M_t\) independent of \(m\).
For a single appended term one can multiply its row by the inverse of the left unit, then restore the old row by multiplying its columns on the right by that unit because the sites are disjoint.
Removing the right unit and nonzero scalar leaves the increment of adjoining a single new \(a_j\) to \(C_m\).
[C673 (6)](../../claims/Yin_C_A0673_v1.md#elementary-matrix-comparisons) bounds every subsequent increment by the same \(z_{m+t}-z_m\).
The last two appended matrices sum to the identity, so the total rank is at least \(h\).
For fixed \(t\), taking \(m\) to infinity gives \(1-z\le(1-c/d)^t\), which tends to zero for both lamps.

### Selecting one scalar

Multiplication on the \(k\)-space \(K\) gives a unital representation into matrices over \(kW\), with block size \([K:k]\).
Division by this size normalizes the rank and restrictions to \(kW\) give permuted direct sums.
The rows of successive powers factor through their predecessors by right diagonal multiplication.
Conjugation by the diagonal generator scales \(E_{12}\) by \(p^b\), hence sends \(w\) to \(w^{p^b}\).
Conjugating simultaneously on the finite union of sites and using Frobenius on the commuting differences gives constant rank \(z_m\) along the powers \(p^{bj}\), also for cyclic lamps by the congruence.
Consequently (6) on these rows has value \(z_m\).

After adding the second row to the first in (7), the scalar columns are \((U,0)^{\mathsf T}\) and \((V,V)^{\mathsf T}\).
The latter times \(U\) minus the former times \(V\) gives \((0,UV)^{\mathsf T}\).
Subtracting the first copy of \(C\) from the second in the corresponding columns makes the upper right block zero after regrouping.
The lower triangular inequality follows by reversing the two block orders, with no condition on entries of \(C\) for this step.

For each \(i\ge2\) the coefficient of \(B^{n(i-1)}\) modulo \(Z_i\) is \(\prod_{j<i}(\lambda_j-\lambda_i)^n\), a unit.
Thus \(B^{n(i-1)}\in(V,Z_i)\) and \(B^{n^2(i-1)}\in(V,Z_i^n)\).
Both \(Z_i\) and \(B\) are nilpotent modulo the latter ideal, hence so is their commuting combination \(A\).
At a sufficiently large exponent \(N\ge n\) the row \((C^{[N]},A^N,B^N)\) factors through \((C^{[n]},U,V)\).
Its rank is at least \(R(C,A,B)\), even though \(N\) depends on \(i,n\).
Summing (7) cancels the intermediate products, leaving all \(q\) individual ranks on the left and at least \((q-1)R(C,A,B)\) on the right.
The finite sum permits passage to the limit.

Conditioning on the previously chosen coefficients gives one factor \(1-1/q\) per step with the unused entries still present.
The expected total deficiency over the finite list of pairs is at most the sum of \(1-(1-1/q)^{m-1}z_m\) for their respective rows.
First taking a common \(m\), then enlarging the field, makes this bound arbitrarily small without requiring independence between pairs.
Some choice achieves at most the mean, and ordinary scalar rank dominates (6).
A singleton set of sites has no pair constraints.

### Cosets, evaluations and powers

The common coefficients ensure \(gu_x^i=u_{gx}^i g\) on the required translates.
Removing the representatives by diagonal units gives exactly [C704 (7)](../../claims/Yin_C_A0704_v1.md#a-change-of-basis-using-commuting-group-elements) over \(KW\).
The product inequality and adjugate bound the loss at height \(s\) by \(s\binom{s}{2}\delta\) per copy if each difference has deficiency at most \(\delta\).
The heights \(|F|\) and \(|E|\) cost respectively the column and row counts of \(A\) times this loss.
Both final ranks are fixed under field extension, so letting \(\delta\) tend to zero gives both bounds for the same original rank.
Empty support gives zero on both sides.

With \(L=1\) the finite block rank is the ordinary field rank by elimination.
Taking \(F=H\) for finite \(H\) gives the regular value, and \(|T_0F\cup F|/|F|\to1\) gives the squeeze along every Følner net.
A singleton input gives column rank one for a nonzero scalar, hence the lower bound \(1/s\).
Entry selection proves matrix faithfulness.
For \(UV=I\) the idempotent \(P=VU\) has full rank since \(UPV=I\).
The involution with diagonal blocks \(P\) and off-diagonal blocks \(I-P\) conjugates \(\operatorname{diag}(P,I-P)\) to \(\operatorname{diag}(I,0)\), so faithfulness kills \(I-P\).

Multiplication by a lift of a modular inverse reduces the pivot test to (1), and subgroup restriction preserves the regular rank.
Full square rank gives both support projections equal to the identity and hence the affiliated inverse.
The two products with the lifted inverse admit geometric inverses in the completion.
Normalizing the pivot to \(I-pZ\), a vanishing residue gives \(BC=pD_0\), so division yields \(D_0+BA^{-1}ZC\) in both evaluations.
Block sums keep the pivot admissible and division preserves affiliated rank while lowering the least valuation by one.
At the first nonzero digit the integral border in [C738 (10)](../../claims/Yin_C_A0738_v1.md#the-bordered-matrix) loses the same pivot size in the two eliminations.
Thus (2) transfers the \(1/s\) bound to that affiliated value without assuming well-definedness on completed values.
[C587 part 1](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) supplies the completed-zero implication under the additional sign.

All coset inequalities are closed and convex in the rank coordinates.
They survive permutation and restriction because all subgroup pairs are allowed in part 3.
Restriction after averaging on the largest of finitely many degrees also preserves (2), so product compactness gives an initial family satisfying both sets of constraints.
For \(a=1\oplus X\) on \(G^b\), the pair \(G^b\times L\le G^b\times H\) gives precisely \(a\boxtimes A_{E,F}\) after permutations using representatives trivial on the added coordinates.
Division by the rank of \(a\), at least one, preserves (3).
This verifies the invariant compact convex set hypothesis of [C738 part 2](../../claims/Yin_C_A0738_v1.md#bounds-preserved-by-conditioning) for the coset constraints alone.
Its conditioning argument supplies multiplicativity and (2) jointly without assuming (2) itself invariant.

Residual finiteness separates every finite lamp table by a product of finitely many quotients.
The action merely permutes the sites, so [C701](../../claims/Yin_C_A0701_v1.md#examples-and-products) applies on each disjoint union of \(n\) copies with acting group \(G^n\) and the given field.
Every power of an extension of \(G^b\) therefore inherits the required stable finiteness from the corresponding power \(G^{bn}\).
Taking countably many copies of each coset space on each power proves the conditional implication and its contrapositive, also with the torsion-free lamp throughout the torsion-free class.
A deficient \(I+pB\) violates the pivot clause directly and precludes \(D\) by [C469 part 3](../../claims/Yin_C_A0469_v1.md#statement).

### The certificate and its limits

Only (5) and the rank axioms were needed on \(kW\) for (3).
If every restricted comparison had \(h_0\le\alpha(T)\), repetition would give the same assertion for rational coefficients of the order unit \(u\).
In the infimum of C738 with cost \(\alpha\), identities supply trials, and \(x\ge-mu\) implies \(\alpha(T)\ge l-am\) whenever \(ax+lu\le[\bar T]\).
This gives finiteness and, testing rational multiples of \(u\) with identities, the prescribed normalization.
Repetition and direct sums give rational homogeneity and subadditivity with the declared costs, even if a matrix admits several presentations.
The dominated extension is positive since the infimum is nonpositive on negatives of positive elements.
Testing each block itself would give (5), contradicting the premise.

Thus a strict comparison exists in the ordered group.
[C662 (5)](../../claims/Yin_C_A0662_v1.md#passing-to-an-additive-state) reuses the same stabilizing summand at every \(j\).
After \(j\) absorbs its cost, the [shift](../../claims/Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal) costs a fixed \(e_j\) extra copies, so sufficiently large \(m\) gives the strict inequality in the proof.
The unitriangular inverse is a finite polynomial in the strictly upper triangular part.
Absorbing it into an outside multiplier before lifting leaves the middle cost unchanged and makes the reduction the identity.
The regular product bound gives (9).

I read the recursive presentation and decidable word problem for \(G\) as common hypotheses of the two search cases.
For the listed orbits one can work in the subextension on just the required copies, since its identities and ranks persist in \(W\).
Membership tests identify their cosets, and the copy number distinguishes repetitions.
For the regular action one can enumerate finite subgroups \(L_0\) by checking finite multiplication tables in \(G\) and enumerate disjoint translates as above.
One need never decide local finiteness of arbitrary \(L\).
The integral augmentation equations can themselves be enumerated and checked using the finite cyclic group or rational matrices.
Together with enumeration of the two outer matrices this reaches a certificate when promised, with no decision claim in the other direction.

In the spectral calculus \(Z\) acts by \((1-t)/p\) and is integral since \(Y\equiv I\bmod p\).
At \(t>0\) the determinant of the numerical triangular block is \(t^2\), and at zero its nonzero singular value is \(p^{-j}\).
The atom at zero has trace \(h-\operatorname{rk}_W S\) by polar decomposition.
For each fixed \(j\) the positive logarithmic parts are bounded on the compact spectrum, allowing a negative infinite integral without subtracting infinities.
The bound \(2\mathcal P(Y)\le2h\log M\) gives the claimed strict test since \(h-\alpha(T)>0\).
The argument permits growth of the coefficients of \(Z^j\).

### Reused evidence and source completeness

Restoring the original selectors and omitting later assessments in memory reproduced the candidate blobs in [R689](Yin_R_A0689_v1.md#finding), [R655](Yin_R_A0655_v1.md#finding), [R652](Yin_R_A0652_v1.md#finding), [R624](Yin_R_A0624_v1.md#finding), [R614](Yin_R_A0614_v1.md#finding), [R538 v2](Yin_R_A0538_v2.md#finding), [R533](Yin_R_A0533_v1.md#finding) and [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic).
The full C662 v1 blob matches the revision checked in R614 against [R613](Yin_R_A0613_v1.md#finding).
I reuse their independent coverage only for the unchanged inputs below and checked the applications here separately.

I checked [Nica, arXiv v1, p. 1](../../literature/pdf/Nic13--arxiv-v1.pdf#page=1) for Malcev's theorem, [Lemma 2.6, pp. 4–5](../../literature/pdf/Nic13--arxiv-v1.pdf#page=4) for Minkowski's integral congruence argument and [Remark 2.9, p. 6](../../literature/pdf/Nic13--arxiv-v1.pdf#page=6) for the elementary commutator.
The matrix lamp is finitely generated and linear over \(\mathbb Q\).
The lemma as stated concerns \(\mathrm{SL}_n(\mathbb Z)\), and the local valuation proof above works in \(\mathbb Z[1/p]\) since \(l\ne p\).
I checked [Milne, version 4.03, II, Lemma 2.6, pp. 76–77](../../literature/pdf/Mil96--v4.03.pdf#page=85) for the augmentation quotient, with opposite signs on the generators.
These are attributions for calculations established locally.

[Hung and Li, arXiv v4, Definitions 2.7 and 3.1, pp. 7–8](../../literature/pdf/HL23--arxiv-v4.pdf#page=7) give the rectangular axioms and the orientation of comparison used here.
I accept [Hungerford's Zorn lemma, p. 13](../../literature/pdf/Hun74.pdf#page=39) for the extension arguments, [Theorem V.3.2, p. 258](../../literature/pdf/Hun74.pdf#page=284) for the finite splitting fields and [Proposition VII.3.7, p. 353](../../literature/pdf/Hun74.pdf#page=379) for the adjugate in the unital commutative subring.
The polynomial \(X^{p^j}-X\) has derivative \(-1\), so its splitting field contains at least \(p^j\) elements.
The display preceding Lemma 1 of [Bostan and Dumas, arXiv v1, p. 2](../../literature/pdf/BD10--arxiv.pdf#page=2) gives the Vandermonde product in the column convention, with the polynomial proof in C704 covering specialization even at zero divisors.

I checked [Jaikin-Zapirain, pp. 476–478](../../literature/pdf/JZ19.pdf#page=13) against the [affiliated ring source unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and accept the support and rank facts at this scope.
Adjoints convert the row convention to columns.
The group labels of the integral expressions and the inverse lift lie in a countable subgroup, with right coset decomposition preserving the support projections and trace.
[Proposition 5.1(4)–(5), pp. 482–483](../../literature/pdf/JZ19.pdf#page=19) uses a related product argument for comaximal factors and scalar shifts.
[Proposition 5.10, pp. 488–489](../../literature/pdf/JZ19.pdf#page=25) assumes a regular Sylvester rank for general pencils.
Neither comparison supplies (8) with an arbitrary retained row and powers, which was checked directly above.
I found no outstanding source issue at these uses and did not re-audit the full external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C739 v1 proposal](../../claims/Yin_C_A0739_v1.md#decision-initial) | Fixed input, introductory observation and declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0739_v1.md#statement) | Both lamps and actions, all four parts, quantifiers and conditional separation. |
| [Finding](#finding) | [Lamps](../../claims/Yin_C_A0739_v1.md#integral-tests-in-the-lamps) | Residual finiteness, torsion, finite actions, disjoint sites, conjugations, commutators, augmentation and costs. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_A0739_v1.md#rows-of-commuting-differences) | Tensor costs, column increments and order of limits. |
| [Finding](#finding) | [Scalars](../../claims/Yin_C_A0739_v1.md#a-scalar-over-a-finite-field-extension) | Extended ranks, (6)–(8), telescoping and simultaneous selection. |
| [Finding](#finding) | [Cosets and powers](../../claims/Yin_C_A0739_v1.md#cosets-and-direct-powers) | Change of basis, all consequences, rational evaluations, conditioning and stable finiteness. |
| [Finding](#finding) | [Certificate](../../claims/Yin_C_A0739_v1.md#a-finite-comparison-certificate) | Statement and full proof of (9), search hypotheses, integral tests and logarithmic upper bound. |
| [Finding](#finding) | [C738 v1](../../claims/Yin_C_A0738_v1.md#statement) | Parts 1–2, conditioning with added constraints, order unit comparison and border (10). |
| [Finding](#finding) | [C704 v1](../../claims/Yin_C_A0704_v1.md#statement) | Regular sites, (5)–(7) and first-precision coset consequences. |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | Integral augmentation equation (9) alone. |
| [Finding](#finding) | [C673 v1](../../claims/Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Product inequality and (6) for rectangular matrices. |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Completed zero under the sign and division in (6). |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#completed-rational-evaluations) | Stable finiteness under faithfulness and the two eliminations. |
| [Finding](#finding) | [C701 v1](../../claims/Yin_C_A0701_v1.md#examples-and-products) | Untwisted permutation actions with locally embeddable lamps at each fixed power. |
| [Finding](#finding) | [C662 v1](../../claims/Yin_C_A0662_v1.md#passing-to-an-additive-state) | Rational cone, state correspondence, stabilization (5) and triangular shift (3). |
| [Finding](#finding) | [C469 v1](../../claims/Yin_C_A0469_v1.md#an-integral-test-confined-to-a-kernel) | Integral test and part 3 under the sign. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, signs, evaluation faithfulness and scope of the converse only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, individual divergence and complexity distinction only. |
| [Finding](#finding) | [Nica](../../literature/pdf/Nic13--arxiv-v1.pdf#page=4) | Malcev's theorem on p. 1, Lemma 2.6 and Remark 2.9 for attribution. |
| [Finding](#finding) | [Milne](../../literature/pdf/Mil96--v4.03.pdf#page=85) | II, Lemma 2.6 on the integral augmentation quotient. |
| [Finding](#finding) | [Hung and Li](../../literature/pdf/HL23--arxiv-v4.pdf#page=7) | Definitions 2.7 and 3.1. |
| [Finding](#finding) | [Hungerford, choice](../../literature/pdf/Hun74.pdf#page=39) | Zorn's lemma for partial extensions. |
| [Finding](#finding) | [Hungerford, splitting](../../literature/pdf/Hun74.pdf#page=284) | Theorem V.3.2 for a polynomial over the prime field. |
| [Finding](#finding) | [Hungerford, adjugate](../../literature/pdf/Hun74.pdf#page=379) | Proposition VII.3.7 over a commutative ring with identity. |
| [Finding](#finding) | [Bostan and Dumas](../../literature/pdf/BD10--arxiv.pdf#page=2) | Vandermonde product preceding Lemma 1. |
| [Finding](#finding) | [Jaikin-Zapirain](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support projections, relative inverses and ranks. |
| [Finding](#finding) | [Scalar shifts](../../literature/pdf/JZ19.pdf#page=19) | Proposition 5.1(4)–(5) for comparison only. |
| [Finding](#finding) | [Pencils](../../literature/pdf/JZ19.pdf#page=25) | Regularity hypothesis of Proposition 5.10 for comparison only. |
