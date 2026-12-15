---
author: Yin
---

# Independent review of compatible ranks and character sums on products of subgroups

## Finding

At 2026-12-15T20:22 UTC I independently reviewed for Yin the entire [C680 v1 candidate](../../claims/Yin_C_A0680_v1.md#decision-initial) at Git blob `a55177624b6ee080e6dd9819c0697c0aacbadfce`.
I worked in a separate context and took no part in developing the argument.
I first formed findings from the fixed text, the applicable rules, the relevant portions of A0008 v2, the mathematical inputs and the original sources.
Only then did I consult upstream review findings, verify their applicability and complete the attribution checks below.
No development dialogue, drafts, strategy discussions or author defenses entered the review.

All three assertions hold.
I read \(A\) in (1) as the intermediate subring, as specified by the coefficient ring terminology and the use of the quotient rings \(A/p^a A\).
Every family satisfying C663 (1)–(2) has the claimed first rank on every indicated subgroup.
Factorization through the larger ring is an existence assertion for a simultaneous family.
Part 3 establishes the single-group implications under the stated covering condition on \(G\) or \(S\).
This finding makes no Task completion assessment and gives no conclusion about arbitrary products, the unrestricted single-group implication or the converses in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question).

### Passing to the intermediate ring

In C598 the dilation, the coefficients \(H D_i H\), the pencil and the full matrices \(Y,W_j\) before restriction use only ring operations, adjoints and integral scalar maps.
The omitted copies are zero summands, and the shear and identifications of the copies of the kernel are performed on the retained spaces.
Thus (1) applies to the actual matrices for which the determinant sign is needed.
The normalized corner logarithms still have to be multiplied by the traces of the respective units.
The constant term in C598 (8) is finite since the bounded factors have logarithms bounded above and the full test at \(j=1\) excludes a negative infinite term.
The limit in \(j\) precedes the limit in the even power.
This verifies the extension of C598 (2), including zero support.

For coprime \(q_i\) the ideals \(q_i A\) are pairwise comaximal by integer Bézout identities.
Their intersection equals \((\prod_i q_i)A\), since for coprime \(m,n\) and \(x\in mA\cap nA\) one has \(x=(rm+sn)x\in mnA\) when \(rm+sn=1\).
Thus the interpolation numerator has an exact quotient in \(A\), and the scalar at each node is congruent to one modulo its modulus.
For \(\ell\ne p\), clearing a power of \(p\) proves injectivity on the indicated integral quotient, and multiplying that power by its inverse modulo \(\ell^b\) gives surjectivity.
At \(p\), a zero quotient would imply \(1/p\in A\), whose scalar logarithm is negative.
No injectivity of the integral quotient map at \(p\) is used.

The shift in C662 loses a fixed number of copies per chain, independent of the number of diagonal blocks.
The free upper entries can be lifted simultaneously in \(A\) by the same comaximality.
The outside factors lift separately, while the middle lifts used for comparison are fixed.
The support calculation for \(J F(z)^m J\) in C663 still has restricted diagonal \(H^{m+2}\), and the selfadjoint dilation doubles the ranks and logarithm by polar decomposition.
The limits for the power, number of copies and repetitions of the stabilized comparison thus give C663 (4) for lifts in \(A\).
Identities have logarithm zero, so (6) there is still finite and normalized on the order unit.
The tests for finitely many matrices are closed affine inequalities on the compact convex sets of dominated ranks.
A separating vector approximated by nonnegative rational weights would yield one block sum over \(A\) violating (9) there, by taking a maximizer at each modulus for that sum.
This checks the simultaneous choice for arbitrary cardinality.

Convexity for powers of a scalar and the bound on that scalar force the normalization in C663 (11).
The other prime factors act by units in each quotient.
Rescaling a singular lift by a positive integer adds its regular rank times the scalar logarithm, so (12) there and its nonnegative partial sums persist.
The closed conditions pass to a cluster point over finite sets of primes and heights.
Convexity gives increasing increments bounded by the regular rank, since any larger increment would eventually violate the bound on their averages.
This establishes the summed estimate and the asserted factorization by restriction.
For the product in (3) the two complementary scalar matrices of C673 at height \(a+b\) have values \(bn\) and \(an\) in inner dimension \(n\).
The stacked column costs at most \(f_a(X)\) above the first scalar matrix and erasing the other upper block costs at most \(f_b(Y)\).
These comparisons need only compatibility and the Sylvester axioms.
A square matrix of size \(d\) with first value \(d\) has value \(nd\) at height \(n\) by the increasing increments and the size bound.
For coefficients in \(\mathbb Z_p U\) a single integral lift through the largest height under consideration realizes all lower reductions.

### The two uses of finite support

At height \(a\), integral polynomials supported on \(E\) with value zero form an additive subgroup containing \(p^a\mathbb Z^E\).
For each such \(z\), (3) gives \(\mathcal P(z)\ge a r(z)\log p\), so the logarithm of \(p^{-a}z\) is nonnegative.
This holds for all differences and after changing an integral representative.
Two distinct classes in the same box of side \(1/s\) would give a nonzero convolution of norm less than one.
Its support has positive trace by faithfulness, contradicting the sign of the omitted-zero logarithm.
A coefficient prime to \(p\) gives order \(p^a\) in the coefficient quotient, independently of the rank's kernel.
This proves (4), also for \(s=1\).

In class at most two, take the subgroup generated by the support of \(b\).
The construction after C646 (6) with \(a=d=1\) gives a nonzero \(c_m\) with norm bounded by \(|B_{j+m}|p^{m\eta}\), where \(\eta=1-|B_j|/|B_{j+m}|\to0\) and \(\log|B_{j+m}|=o(m)\).
The index bound uses independence of the translates of \(\bar b^m\) over \(k\).
Regular rank one for \(c_m\) has a separate justification.
The cyclic series in [C583](../../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups) makes this finitely generated torsion-free nilpotent subgroup locally indicable.
By [JZLA20, Corollaries 6.2–6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof), the division closure of its complex group algebra in the affiliated algebra is a division ring.
Thus \(c_m\) has zero kernel there and on all right cosets.
Modulo \(p^m\) the chosen \(c_m\) is a left multiple of \(b^m\).
The logarithmic deficit in (3) is at most \(\log\|c_m\|/\log p=o(m)\).
For \(m\ge2\), iterating the product bound at heights \(m-1,1\) and then downwards gives \(m-o(m)\le f_m(c_m)\le m\rho(\bar b)\).
The scalar size bound gives equality \(\rho(\bar b)=1\) in the limit.

### Localization and the cyclic step

The ordinary group algebras of the torsion-free elementary amenable subgroups are domains by [Kropholler, Linnell and Moody, Theorem 1.4, p. 676](../../literature/pdf/KLM88.pdf#page=2).
The class on that page includes the hierarchy in C646, and the prime field and all its finite extensions are division rings.
Amenability and the domain property give both Ore conditions by [Tamari's theorem as stated by Linnell, Theorem 2.6](../literature/Lin06/Yin_U001.md#amenable-domain-localization).
The finite-support dimension argument there works for either translation convention by inversion.
These fractions are algebraic and require no embedding of a positive-characteristic field in the affiliated algebra.

For \(K\triangleleft L\), conjugation preserves the embedded \(D_K\) in \(D_L\).
Clearing a common left denominator reduces independence of the coset representatives over \(D_K\) to disjoint supports over \(kK\).
The resulting ring \(R\) contains the denominators' inverses and each element is a left fraction.
In particular clearing \(xs^{-1}\) for \(x\in kL\), \(0\ne s\in kK\), gives the left Ore equation in \(kL\).
The denominators are regular and have rank one by the induction hypothesis.
This verifies the assumptions of [Jaikin-Zapirain and López-Álvarez (1), p. 6](../../literature/pdf/JL20--arxiv-v1.pdf#page=6).
For the explicit extension a common left multiple preserves rank because either multiplying scalar has full rank on each row.
In the product calculation \((tXs^{-1})s=tX\) uses a full scalar matrix on the columns, so no interchange of \(s\) with \(X\) is needed.
A common denominator for all blocks preserves the triangular and direct sum tests.

For finite quotient, right multiplication by a nonzero element of \(R\) is an injective endomorphism of a finite-dimensional left vector space over \(D_K\).
Surjectivity gives a left inverse, which is also a right inverse in the domain.
For infinite cyclic quotient the powers of one lift give the Laurent basis and the automorphism is conjugation on \(D_K\).
For \(C=\{g\in L:[K:C_K(g)]<\infty\}\) the subgroup \(\Delta=K\cap C\) is central in \(C\) by the finite-index centralizer argument of C646.
Since \(C/\Delta\) embeds in the cyclic quotient, \(C\) has class at most two and is torsion-free.

For a nonzero central \(z\), translating \(b,a=bz\) together preserves that equation and makes \(b|_C\ne0\).
The same finite combination in C646 (5) applied to both lifts survives reduction with \(w\ne0\).
All the right multipliers commute with \(z\), so cancellation on the left in \(D_L\) gives \(a|_C=(b|_C)z\ne0\).
Their ranks in \(R\) are one by the preceding case, forcing \(\rho'(z)=1\).
Clearing denominators over the center and reducing matrices over its fraction field gives equality there with the rank induced by \(D_L\).
The matrix axioms are exactly those on p. 3 of the cited arXiv v1.
For infinite inner order [Corollary 5.2, p. 20](../../literature/pdf/JL20--arxiv-v1.pdf#page=20) gives uniqueness outright.
For finite inner order [Theorem 5.8, pp. 24–25](../../literature/pdf/JL20--arxiv-v1.pdf#page=24) gives injectivity of restriction to the center.
Thus the two ranks agree throughout \(R\).

In an abelian quotient take the subgroups generated by the first \(i\) of the finitely many chosen generators.
Their preimages form normal steps with cyclic quotients and are torsion-free as subgroups of \(L\).
Finite support suffices both here and at directed unions.
Starting with the trivial subgroup therefore proves scalar fullness at every stage.
The same fraction rule on \(kQ\) gives the ordinary division ring rank on all matrices, by elimination over \(D_Q\).

### The character sum at a fixed precision

The intersection \(F\cap Q\) is trivial by finiteness and torsion-freeness, so the coordinates in \(FQ\) are unique.
At \(g\in F\) the coefficient of \(Xf\) is \(\Phi(fg^{-1})=\Phi(g^{-1})\Phi(f)\).
Multiplying on the right by the original label \(q\) gives (5) with no normalizer assumption.
The separate product \(B\times Q\) is used only to represent the commutative coefficients of \(W\).

Failure of (2) gives \(0\le h<ej\) for the least uniformizer exponent after multiplication by \(p^j\).
The finite free cyclotomic module has \(pO=\varpi^e O\) and residue field \(k\), including the scalar level and \(p=2\).
Consequently reduction of \(w'\) has a nonzero component on some field factor of \(kB\).
For each cyclic factor of order \(m\) the derivative \(mT^{m-1}\) is coprime to \(T^m-1\).
Thus the successive decompositions are products of fields, including the single factor \(k\) when \(B\) is trivial.
For \(z'=3z^2-2z^3\) one has \(z'-z=-(2z-1)(z^2-z)\) and \((z')^2-z'=(4z^2-4z-3)(z^2-z)^2\).
Completeness gives an idempotent with the prescribed reduction.
Its action on the first layer is nonzero, hence \(E\bmod p\ne0\).

On every layer \(\varpi^i OB/\varpi^{i+1} OB\) for \(0\le i<e\), \(M\) acts as the identity off the selected factor.
On that factor its kernel on \(kQ\)-columns is zero by identifying the columns with \(k'Q\) and applying the domain result over \(k'\).
A common right denominator would turn a nonzero kernel column over \(D_Q\) into such a column over \(kQ\).
Thus every diagonal block has full first rank by part 1, and a basis adapted to the filtration gives \(f_1(M)=d\) by triangularity.
Fullness at every height then preserves rank under right multiplication by \(M\).

Since \(E\) commutes with the coefficient matrices and \(E^2=E\), the \(I_d-E\) term vanishes and \(\Pi^{l+h}EXM=\Pi^l EXc\).
Here the only commutations past group labels are by constant coefficient matrices.
At height \(n+j\) the product bound uses \(f_j(c I_d)=0\) because \(c=p^j a\) in \(A\).
Also \(\Pi^{ej}=p^j V^j\) with \(V\) invertible, giving the last equality of (6).
Writing \(g(i)=f_{n+j}(\Pi^i EX)\), one obtains \(g(i)\le g(i+ej-h)\) for every \(i\ge h\).
The step is positive and \(g(i)=0\) for \(i\ge e(n+j)\).
In particular \(f_n(EX)=g(ej)=0\).
The same entry of \(EX\) has an identity coefficient prime to \(p\) for every \(n\), since that coefficient matrix is \(E\).
Row and column selection and (4) contradict this for \(n>|F|\log_p|F|\).
The extra height is arbitrary with \(c,j,F\) fixed.

### Recovery with varying subgroups

For each prime, C604 supplies an adjoint-closed intermediate ring with (1) on \(G\) or \(S\) from \(D(G)\) alone.
In the latter case its auxiliary sofic product estimate follows from \(D(G)\).
Translation and restriction take the coefficients to \(b_u=x_{tu}\), and C604 (1) puts the divided restriction of any lift in this ring.
The geometric expansion in C597 (7) gives an envelope \(N(i)=D^{i+1}\) even on the coset, so \(1+\log_p(1+N(i))=O(1+i)\).
C601 (5) fixes the integer cost \(D(l)\) from this envelope before the choice of \(j,F,Q\).
Only the finite character construction there is used, independently of its later group hypotheses.

For the product covering the chosen lift, the identity coordinates of \(B,Q\) in (2) give valuation at least \(j\) for each character sum of the undivided coefficients on \(P\).
The same holds for \(b_u\) by congruence, including zero residues.
The restriction to \(P\) obeys the same envelope at every precision.
The character combination has cost at most \(D(l)\), so its sum has valuation at least \(j-D(l)\ge l\).
Every term off the identity already has valuation at least \(l\) and the weight at the identity is one.
Consequently \(v(x_t)\ge l\) for every \(l\), without a bound on the orders of the varying finite subgroups.
The argument includes the trivial character group and empty visible support.

Under \(D(G)\), C587 gives both pivot inverses and the homomorphism from completed rational values to affiliated ones.
The preceding kernel calculation gives the reverse zero test.
If \(\bar X\bar Y=I\), the affiliated identity \(Y(XY)^{-1}X=I\) follows by finiteness and transfers entrywise to the completion and then modulo \(p\).
C587's multiplication representation and finite field specialization apply at all matrix sizes.
Varying \(p\) proves the stated \(\mathrm{EF}_p(G)\) and \(\mathrm{SF}_+(G)\) consequences.
In the semidirect product example the finitely many kernel coordinates generate a finite abelian subgroup and the complement supplies \(Q\), whether or not its action preserves that finite subgroup.

### Review reuse and attribution

Restoring each original selector and omitting the later assessment in memory reproduced the candidate blobs recorded in the following independent findings.
I used [R546](Yin_R_A0546_v1.md#finding), [R614](Yin_R_A0614_v1.md#finding) and [R624](Yin_R_A0624_v1.md#finding) for the unchanged integral comparisons, [R564](Yin_R_A0564_v1.md#finding) for the box count and [R597](Yin_R_A0597_v1.md#finding) for the multiplier, isolation and hierarchy.
I used [R540](Yin_R_A0540_v1.md#finding), [R543](Yin_R_A0543_v1.md#finding) and [R545](Yin_R_A0545_v1.md#finding) for the cyclotomic inputs and word count, [R549](Yin_R_A0549_v1.md#finding) for the uniform character cost, [R553](Yin_R_A0553_v1.md#finding) for the restriction of lifts and [R533](Yin_R_A0533_v1.md#finding) for evaluation and field specialization.
For C662 I checked the axioms, shift and stabilization directly at blob `d6a71c39967dcb94ee49734d4353b2dffcb4d3a6` identified in R614 and compared the shift with [R613](Yin_R_A0613_v1.md#finding).
The qualification concerning augmentation there has no bearing on the proof.
The [reviewed C587 decision](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) supplies the weak Nullstellensatz attribution requested in R533.

I checked the cited Kropholler, Linnell and Moody statement in the published paper, Linnell's Theorem 2.6 in arXiv v2, the Sylvester rank and localization conventions and both skew Laurent statements in arXiv:2012.15844v1, and the analytic division ring statements in JZLA20 arXiv v4.
I accept those inputs at the stated scopes without re-auditing the external proofs.
The extension formula in C680 also has a direct verification.
For the finite abelian decomposition and the Chinese remainder theorem I checked [Hungerford, II.2.1–2, p. 76](../../literature/pdf/Hun74.pdf#page=102) and [III.2.25, p. 131](../../literature/pdf/Hun74.pdf#page=157).
The rings have identity and the relevant ideals are pairwise comaximal.
For attribution of the idempotent iteration I checked the [second proof of Stacks Project, Lemma 10.32.6, tag 00J9](https://stacks.math.columbia.edu/tag/00J9).
The ideal generated by \(p\) is nilpotent in each \((\mathbb Z/p^n\mathbb Z)B\).
Passage to \(\mathbb Z_p B\) uses the complete finite free module and the displayed error identity.
These checks supply the additional attributions for the character argument.
I found no unresolved mathematical dependency or source identification issue at the uses reviewed here.
I did not assess priority or reproduce the reported search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C680 v1 statement](../../claims/Yin_C_A0680_v1.md#statement) | All three parts, the intermediate ring, quantifiers on ranks and primes, varying supports and semidirect product example. |
| [Finding](#finding) | [C680 v1 argument](../../claims/Yin_C_A0680_v1.md#argument) | Whole proof including (3)–(6), simultaneous construction, localization, the group induction, character components and recovery. |
| [Finding](#finding) | [C598 v1](../../claims/Yin_C_A0598_v1.md#acting-on-the-support-of-the-constant-coefficient) | Polynomial inequality (2), truncation, full determinant tests and coprime interpolation over the intermediate ring. |
| [Finding](#finding) | [C662 v1](../../claims/Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal) | Rectangular rank axioms, shift (3) and stabilization (5). |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#statement) | Conditions (1)–(2) and the lift, separation and precision arguments (4)–(12). |
| [Finding](#finding) | [C673 v1](../../claims/Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Full scalar multiplication, subadditivity and the two-height product inequality. |
| [Finding](#finding) | [C614 v1](../../claims/Yin_C_A0614_v1.md#a-lower-bound-from-translates) | Box count on the subgroup of classes of fixed precision. |
| [Finding](#finding) | [C646 v1](../../claims/Yin_C_A0646_v1.md#multipliers-of-nilpotency-class-at-most-two) | Small multiples after (6), the norm bound and regular rank one. |
| [Finding](#finding) | [C646 v1 isolation](../../claims/Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) | Simultaneous formula (5) on two integral lifts. |
| [Finding](#finding) | [C646 v1 hierarchy](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Extension and directed union steps, amenability and centrality of the intersection. |
| [Finding](#finding) | [C583 v1](../../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups) | Infinite cyclic series for the finitely generated torsion-free nilpotent subgroup. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollaries 6.2–6.3 on p. 31 for complex coefficients and locally indicable groups. |
| [Finding](#finding) | [Kropholler, Linnell and Moody](../../literature/pdf/KLM88.pdf#page=2) | Theorem 1.4 for ordinary group algebras over the two types of finite field. |
| [Finding](#finding) | [Linnell](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 for amenable domains and both denominator conventions. |
| [Finding](#finding) | [Jaikin-Zapirain and López-Álvarez (1)](../../literature/pdf/JL20--arxiv-v1.pdf#page=6) | Sylvester axioms on p. 3 and left Ore extension on p. 6. |
| [Finding](#finding) | [Corollary 5.2](../../literature/pdf/JL20--arxiv-v1.pdf#page=20) | Uniqueness for infinite inner order. |
| [Finding](#finding) | [Theorem 5.8](../../literature/pdf/JL20--arxiv-v1.pdf#page=24) | Restriction to the center for finite inner order. |
| [Finding](#finding) | [C592 v1](../../claims/Yin_C_A0592_v1.md#finite-character-values-and-division) | Free cyclotomic levels, residue and uniformizer powers. |
| [Finding](#finding) | [C595 v1](../../claims/Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Unit factorization and valuation ring. |
| [Finding](#finding) | [Hungerford II.2.1–2](../../literature/pdf/Hun74.pdf#page=102) | Cyclic factors of the finite abelian groups. |
| [Finding](#finding) | [Hungerford III.2.25](../../literature/pdf/Hun74.pdf#page=157) | Simultaneous lifts in the intermediate ring and polynomial quotients over finite fields. |
| [Finding](#finding) | [Hungerford III.3.9 and III.3.11](../literature/Hun74/Yin_U006.md#hun74-principal-ideals) | Bézout coefficients and comaximality for distinct polynomial factors. |
| [Finding](#finding) | [C680 v1 idempotent lift](../../claims/Yin_C_A0680_v1.md#a-single-left-character-sum) | Polynomial iteration modulo each prime power as in the second proof of Stacks Project, Lemma 10.32.6, tag 00J9, and the local completeness argument. |
| [Finding](#finding) | [C604 v1](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Adjoint closure, logarithm and divided lifts for both choices of subgroup. |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Pivots, well-defined evaluation under the single-group bound, reverse test and stable finiteness. |
| [Finding](#finding) | [C597 v1](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Compatible valuations and the exponential word bound (7) for a coset. |
| [Finding](#finding) | [C601 v1](../../claims/Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform finite character combination (5) for the identity map of the varying primary group. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace and omitted-zero conventions, rational evaluations and scope of the single-group implications only. |
