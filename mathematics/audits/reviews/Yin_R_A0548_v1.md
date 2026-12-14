---
author: Yin
---

# Independent review of restriction of the rational evaluation kernel to perfect subgroups

## Finding

At 2026-12-14T11:28 UTC I independently reviewed for Yin the entire [C600 v1 candidate](../../claims/Yin_C_A0600_v1.md#decision-perfect-subgroups) dated 2026-12-14T11:24 UTC.
Its unfiltered Git blob was `daf635c5911bb1cc8822c3b236ea8a533509660b`.
I worked in a separate agent context and took no part in proof development.
I received the locator, hash and scope without the development dialogue, author defenses or prior findings on C600.
The coordinator also identified the review of C597 while I was checking that input.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the source passages before reading any project review, including R508 for format.

**The proof establishes (1), the assertion for a possibly smaller perfect subgroup, the simultaneous bounds and restriction (3), and the injectivity and modular conclusions under their stated hypotheses.**
I found no unresolved mathematical dependency.
The argument assumes local finiteness of the indicated normal subgroups and \(D(G^m)\) for every positive \(m\).
It leaves open the case of nontrivial perfect subgroups and the general lower bounds of A0006.

### One bound for the diagonal embeddings

For \(L^m\) the finite factor \(J^m\) acts by its regular permutations.
Representing those labels over \(G^{(r+1)m}\) multiplies the regular sum trace by \(|J|^m\), preserving the determinant inequality with zeros omitted.
Projection detects the last factor, and composing the other projections with separating maps to sofic groups detects every coordinate outside \(S\).
Conversely restriction of any homomorphism to a sofic group kills each coordinate copy of \(S\).
For a normal subgroup \(A\) as in the argument, its coordinate intersection \(A_i\) inherits all the required properties and lies in \(N\).
Commutation with one coordinate gives \([B_i,G]\le A_i\).
Every element of \(A\) has \(p\)-power order, since a cyclic subgroup of any other prime order would violate local \(p\)-indicability.
Thus each finitely generated subgroup of \(B_i\) has finite abelian \(p\)-group image modulo \(A_i\).
A nontrivial image gives the required quotient of order \(p\), and a subgroup in the kernel inherits the condition from \(A_i\).
Normality and \(B_i\le S\) now give \(B_i\le N\).
Finite lists in \(N^{r+1}\) lie in products of finite \(p\)-groups, proving the reverse inclusion for the largest subgroup.

Left translation preserves the kernel, and the zeroth coordinate makes each \(\Delta_U\) injective.
Right cosets of its image carry copies of the original regular representation, preserving the affiliated inverse and its products.
The modular inverse maps to a modular inverse, so the embedded pivot remains admissible.
At each precision the induced map takes the completed inverse to the inverse of that pivot at that precision.
Hence the sum defining \(y\) has zero affiliated value.
The last coordinates separate the selected cosets, and the zeroth coordinate excludes every label outside \(N\).
After removing the right coset representatives, the finitely many labels of the truncation and the prescribed \(F^{r+1}\) fit in one finite subgroup \(E\) of \(N_L\).
Applied to the difference from the collected lift, C587 (6) permits \(k\) successive divisions by \(p\) inside the rational ring.
In C595 (2) a word containing \(n\) scaled coefficients with arbitrary \(RE\) factors belongs to \(K^n\), regardless of the order or repetition of the cosets.
The common bound survives finite sums and the \(\mathbb Z_p\)-span.
Restricting to the subgroup algebra simply retains its coordinates.
Changing a lift adds an integral element already in the algebra.

### Prescribed precision and restriction

The family of fibre minima with \(a_1=1\) satisfies \(n_a(k)\le 1+n_b(k)\), so the logarithmic denominator grows by at most an additive constant.
For finite support, interpolation treats all the nonidentity points at once.
For infinite support I checked the following estimates directly in C597.
For roots at level \(m\) the denominator cost of each normalized linear factor is \(1/d_m\).
At the same level a ratio of order \(p^u\) contributes \(1/d_u-1/d_m=\sum_{j=u}^{m-1}p^{-j}\) away from a zero.
The nested intervals give at least \(\lfloor\lambda_m p^j\rfloor\) selected positions in each relevant coset, losing at most \(1/(p-1)\) after summation.
At roots of lower order each normalized factor has valuation zero.
The divergent sum of \(1/m_k\) exhausts the decreasing proportions after finitely many levels even with the enlarged \(M\).
The accumulated loss \(\sum_{j<m}j(\lambda_j-\lambda_{j+1})\) is at most \(r_m/4\).
The cutoff \(V\) leaves finitely many extra zeros, and their denominator cost is bounded by \(\sum_{m>M}p^{m/2}/d_m<1\).
Consequently the weighted valuations at levels \(m>M\) are at least \(3r_m/4-1/(p-1)-1>l\) when \(v(a_\zeta)\ge r_m\).
Every remaining nonzero term there has valuation greater than \(V-\sum_m\lambda_m-1=l+1\).
Taking minima therefore gives (4) for all labels with no moment hypothesis.

The subgroup \(B\) is normal as the inverse image of a subgroup of the abelianization.
For \(H/B\), a faithful character on each chosen nontrivial cyclic subgroup extends since \(p\)-th roots exist in \(\Gamma\) and powers prime to \(p\) act bijectively.
Only finitely many labels need to be detected at precision \(l\).
At the first detecting index the earlier factors equal one and the later factors cost at most \(\sum_{j>i}d_j\), precisely the reserve in (4).
If no character detects a label outside \(B\), its coefficient already vanishes modulo \(p^l\).
This includes the empty family, when \(W=1\).

Expanding \(W\) fixes \(d\) before \(k=l+d\) and \(E\) are chosen.
Finiteness of \(E\) puts all needed values in one finite cyclotomic field with the same normalized valuation.
The scalar span is an algebra, and under the character homomorphism each image coefficient is a sum of coefficients times units.
Thus its valuation is still at least \(-c\).
The extra coordinate \(r+j\) realizes \(\psi_j\) with the same first \(r+1\) coordinates for every \(U\).
Multiplication by the integral \(p^dc_j\) changes the scale from \(p^{-k}\) to \(p^{-l}\) in the sum.
The image contains the whole integral group algebra, so (5) permits subtraction outside \(B\) and the support condition permits subtraction on \((E\cap B)\setminus F\).
The remaining generators all lie in this one bounded algebra, which controls mixed products of arbitrary length.

### Perfect subgroups and consequences

At fixed precision only finitely many labels need exclusion from the intersection of a nonempty chain.
One chain member excludes them all by total ordering, so its bound applies to the prescribed finite subgroup of the intersection.
The truncated geometric inverse in C587 uses at most \(k-1\) inner labels and two outer ones, giving C597 (7) and a divergent reciprocal sum on every restriction.
The group generated by perfect subgroups contains each of them in its own commutator subgroup, hence is perfect and characteristic.
In the first application of Zorn's lemma, \(N\) supplies a member and intersections give upper bounds in reverse inclusion.
Since \([V,V]\) contains \(P\), (3) and minimality give \(V=[V,V]=P\).

For \(r=0\) the augmentation of every power is bounded by the same coefficient estimate.
A negative valuation of \(p^{-k}\sum_{h\in F}b_h\) would contradict this by taking large powers.
The discarded terms vanish modulo \(p^k\), so all precisions give (1).
The second application of Zorn's lemma starts at \(P\) and has no lower constraint.
The same restriction forces perfection, and augmentation excludes the trivial subgroup when \(b_1=x_t\ne0\).
The subgroup generated by the nonzero labels retains the full support at each precision, so minimality forces the asserted generation.

If \(P\) is trivial, (1) kills each coefficient separately.
Every perfect image in a solvable group is trivial, and the derived series descends at least as fast as the lower central series.
For C582 (3), \(BC\not\equiv0\bmod p\) with \(A\equiv I\bmod p\) gives a nonzero completed value, hence positive affiliated rank by injectivity.
Elimination adds that rank to the pivot size.
For C582 (5), \(D(G)\) gives rationality for finite support and the prime tests exclude every prime dividing the modulus from the least clearing denominator.
For a lift \(F_0\) of the inverse modulo \(m\) this also applies to \((BA^{-1}C-BF_0C)/m=BA^{-1}((I-AF_0)/m)C\), covering repeated primes.

### Sources and limits

I checked Hungerford's statement of Zorn's lemma and the statement and proof of IV.3.9 in the retained printing and accept them for the two uses above.
In Berrick and Downey I checked Proposition 1.1 and (3.2) with the stated commutator order.
The rational order is dense, and \(E_{ik}E_{kj}=E_{ij}\) with reverse product zero gives the asserted commutator directly.
Each finite list uses finitely many indices and lies in a finite upper unitriangular \(p\)-group.
This establishes the abstract limitation without realizing such an \(N\) or exhibiting a nonzero kernel.

I checked the C597 inputs at blob `84f72ac2c6a55a70f1324e16bcf1a7d4d6be6b3c` and compared them with R545.
For C595, C592, C587 and C582, restoring the candidate selector and omitting the later decision in memory reproduced the reviewed hashes.
The product argument of C559 is unchanged from the blob in R504.
I used the supporting reviews below at the indicated scopes without auditing all underlying analytic source proofs anew.
This finding covers neither novelty nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0600_v1.md#decision-perfect-subgroups) | Open decision of 2026-12-14T11:24 UTC and its inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0600_v1.md#statement) | Identity (1), the perfect subgroup generated by nonzero labels, injectivity, the modular conclusions, simultaneous bounds, (3) and descending intersections. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0600_v1.md#argument) | Whole proof including the auxiliary product, mixed products, (4)–(6), restriction, both minimal subgroups and the McLain example. |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#decision-reviewed-finite-lattices) | The largest subgroup, finite cyclotomic fields and (1)–(2) for the full list of cosets as in [R543](Yin_R_A0543_v1.md#finding). |
| [Finding](#finding) | [C597 polynomials](../../claims/Yin_C_A0597_v1.md#decreasing-proportions-give-uniqueness) | Decreasing proportions and (6) with the altered precision and cutoff, compared with [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C597 zeros](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible valuations and the coset estimate (4). |
| [Finding](#finding) | [C597 support](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Exponential count (7) for a rational expression and its restrictions. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, rational operations, division (6) and bordered elimination as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C592](../../claims/Yin_C_A0592_v1.md#the-remaining-support-and-injectivity) | Both modular implications of injectivity as in [R540](Yin_R_A0540_v1.md#finding). |
| [Finding](#finding) | [C592 rings](../../claims/Yin_C_A0592_v1.md#finite-character-values-and-division) | Uniformizer powers, integral bases and changes of level. |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) | Rationality under the determinant hypothesis, (3), (5) and the use of (12) as in [R527](Yin_R_A0527_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings under group inclusions as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with a finite sofic factor under the sum trace as in [R504](Yin_R_A0504_v1.md#finding). |
| [Finding](#finding) | [Hun74](../literature/Hun74/Yin_U003.md#proof-audit) | Lemma IV.3.9, pp. 195–196, for extension into the divisible abelian group of roots. |
| [Finding](#finding) | [Hun74, Zorn's lemma](../../literature/pdf/Hun74.pdf#page=39) | Statement on p. 13 in both reverse inclusion arguments. |
| [Finding](#finding) | [Berrick and Downey](../../literature/pdf/BD84.pdf#page=1) | Proposition 1.1, p. 249, for the dense order. |
| [Finding](#finding) | [Berrick and Downey, relation](../../literature/pdf/BD84.pdf#page=5) | Equation (3.2), p. 253, for elementary commutators. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omitted zeros and the limits of the conditional result. |
