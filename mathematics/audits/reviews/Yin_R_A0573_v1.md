---
author: Yin
---

# Independent review of the determinant bound under a local condition on convex subgroups

## Finding

At 2026-12-14T15:32 UTC I independently reviewed for Yin the entire [C623 v2 candidate](../../claims/Yin_C_A0623_v2.md#decision-initial) of 2026-12-14T15:28 UTC, unfiltered Git blob `7491c689f30f7c14c3df3f8b81341ee34960a7e8`.
I worked in a separate agent context and took part in neither the proof development nor the revision.
I received the locator, hash and scope, including the example in every bi-order and notice of separate reviews of C621 and C622, without development dialogue or author defenses.
The candidate itself describes the earlier objection to the descent in C621 v1.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before reading [R571](Yin_R_A0571_v1.md#finding), the supporting findings and a format example.
I also compared the two versions of C623.

The proof establishes (3) and (4) with the stated support and group hypotheses, including the alternative imposed directly on the stabilizers in the countable proof.
The example satisfies the local condition at the required jumps in the displayed order and excludes the stronger alternatives at the dyadic jump in every bi-order of the given quotient.
These are restricted lower bounds and a separation of hypotheses for the specified extension.
They leave the general questions of A0006 open.

### The jump and the truncation

The convex subgroups form a chain, so a subset without a least member would give a strictly decreasing sequence by successive choices.
The hypothesis passes to subgroups because the order on each finitely generated subgroup is unchanged.
In a finitely generated abelian group, convexity puts any element with a positive multiple in a convex subgroup into that subgroup.
Thus comparable distinct convex subgroups have distinct rational spans, which bounds the length of a chain in this case.
For normality in general, if \(tLt^{-1}\subsetneq L\), take \(a\in L\setminus tLt^{-1}\).
The elements \(t^iat^{-i}\) witness every strict decrease after intersection with \(\langle t,a\rangle\), contradicting (1).
The opposite inclusion reduces to this one by replacing \(t\) by its inverse.

For \(rAs\) meeting \(gH\), put \(a_0=r^{-1}gs^{-1}\).
Then \(g^{-1}r x s=s^{-1}a_0^{-1}x s\), so the cut on \(A\) is by \(a_0H\).
The conjugation preserves both groups of the jump and the order on their quotient.
Any real bound is dominated by a quotient element, whose inverse image under this order automorphism gives a bound in the original coordinates.
This proves the requisite finiteness after translation and restriction.

The unique least pair in a product gives a homomorphism on nonzero series because the action preserves \(v\) and (2) forces \(v\) to vanish on the units of \(S\).
Normalization on the left by a homogeneous unit therefore costs zero in every matrix size.
If the inverse of the normalized \(P\) has no negative degrees, taking constants in both inverse identities gives inverse constant matrices over \(F\).
Elimination following the constant pivots preserves nonnegative degrees and specializes to the same elimination on constants.
The determinant value is then nonnegative by (2), a contradiction.
This also gives value zero for an identity plus terms in strictly positive degrees.

For the least inverse degree \(b^{-1}<e\), the upper subgroup \(H_i\) of the jump of \(b\) lies in \(G_i\) by the power bounds.
Every removed degree in (6) exceeds \(b\), including those outside \(H_i\) because all degrees are nonnegative.
Thus \(P^{-1}(Q-P)\) is strictly positive in degree by bi-invariance.
The support calculation of C567 applies to the finite union of these positive supports, with finitely many intermediate matrix indices for each contributing word.
It gives the inverse of \(I+Z\) and puts every correction term in \(Q^{-1}-P^{-1}\) strictly above \(b^{-1}\).
Consequently \(Q\) remains full of the same negative value and a term at \(b^{-1}\) survives in its inverse.
If every retained degree were in \(G_{i+1}\), elimination over the corresponding division subring would place that inverse there too, contradicting \(b\notin G_{i+1}\).

### Descent with the prescribed lifts

The first support hypothesis gives a finite set of projected degrees in \(Q\).
In the preimage of the group they generate, the convex cosets and their ordered fibers give exactly the iterated series support condition.
Products group correctly by finite convolution in each of the two orders.
Fullness descends to this division subring by elimination, which also computes the same determinant value because removing a representative costs zero.
Conjugation by each lift acts in order on the inner subgroup, preserves the two coefficient rings and preserves the inner value.
The section factors are homogeneous units in the inner ring.

For an arbitrary unit of \(R_{G_{i+1}}\), write its first term and that of its inverse with left coefficients \(a,c\) and respective degrees \(h,h^{-1}\).
The identity coefficient gives \(a\,\alpha_h(c)f(h,h^{-1})=1\), where \(\alpha_h\) denotes the action and \(f\) the crossed product factor.
The right inverse belongs to \(S\) and equals \(a^{-1}\) in \(F\).
Applying (2) to \(a,a^{-1}\) proves (U) for every inner unit, independently of any matrix inequality at the next stage.
This removes the obstruction in R571.

I checked [C621 v2](../../claims/Yin_C_A0621_v2.md#finite-supports-and-a-change-of-order) at the polynomial input used here.
The finite elimination preserves its least terms in a lexicographic order retaining the signs of its finitely many positive monoid generators.
In each cyclic direction the full section minor in (8) there has negative slope and fixed boundary contributions, so some actual minor has negative value.
Its entries are individual slices multiplied on both sides by powers of a lift chosen as a word in the prescribed representatives.
Successive slices preserve distinct labels, giving one projected term of \(Q\) per nonzero entry by (3) there.
In the original group those words are themselves homogeneous units.
Thus each resulting support is a translate of the entire intersection of \(U\) with one coset of \(G_{i+1}\), by normality.
Since that subgroup lies in \(G_i\), the intersection is itself \(A\cap a'G_{i+1}\) whenever nonempty.

For a fixed original entry, the parts at each level are disjoint after merging equal sets, including the parts retained solely to choose lifts.
Every child has a unique parent, and a repetition excludes all other children of that parent.
Contracting runs of repetitions leaves finite branching because a split occurs at one finite level or never occurs.
An infinite remaining forest would contain a branch of infinitely many strict decreases by repeatedly taking a child with infinitely many descendants.
The associated cosets are nested since they intersect and the subgroups decrease.
This contradicts the second support hypothesis.
Consequently the minima of all parts generate a single finitely generated \(\Delta\).
Inductively both \(r(\min U)s\) for the normalization and \(d^{-1}r(\min U')s\) for the retained representatives belong to \(\Delta\), as do all the subsequent translations supplied by C621.
The nonzero projection retained at each step now gives a witness in \(\Delta\cap G_i\) outside \(\Delta\cap G_{i+1}\).
These intersections are convex in \(\Delta\), contrary to (1).
This proves (3) without an extra support hypothesis on \(D^{-1}\).

### Regular logarithms

In C572 the normalized restriction weight, finite index, finite support and localization in (5)–(9) precede the cyclic comparison.
Clearing denominators of value zero and triangularizing at a cyclic stage give (2) for \(S'\subset D_H\).
The action of \(J_v/H\) preserves the localized ring and weight, with factors in \(H\subseteq (S')^\times\).
The ordered embedding in \(J_0/H_0\) gives (1) whenever it is assumed there.

For the arbitrary right action in C622, the first and third conclusions on (1) there give exactly the two support hypotheses on each matrix in the sufficient test.
The positive paths have only finitely many strict transition words between fixed classes.
For a dense jump quotient the steps fixing a class add nonnegative increments from a finite list in its real coordinate.
For a discrete jump quotient the least occupied degree gives a lower bound, which suffices for finiteness below.
The nested class argument gives stabilization also for the subsets obtained by restricting to a single right orbit.
In particular (3) covers the finite matrices at C620 (5) and \(D_1+M_m\) at (7) for each \(m\).
The latter is over the smaller ring by forward admissibility and is full by interchanging the two factors in \(T^m-I\).
The same denominator gives \(m\delta(T)\ge-\nu(D_1)\) for every \(m\), hence \(\delta(T)\ge0\).
The path alphabet may depend on \(m\).
This uses the sufficient test of C622 independently of its stronger order hypothesis.

Elimination on each exceptional orbit preserves the other site diagonals because the corrections pass through strict advances.
The two systems therefore give (12) of C572 with the same sign.
The positive factor \(v_L(P)[J_{[P]}:J_v]\) in the signed orbit sum and the telescoping over the finitely many letter jumps give the regular logarithm comparison.
The restricted jump comes from intersection by the power bounds, and a dilation fixing its nonzero quotient is trivial on the ambient jump quotient.
Thus the restricted subgroup acting trivially on the jump embeds modulo its upper subgroup in \(J_0/H_0\).
The direct countable alternative is imposed on the actual groups used and needs no claim that a stabilizer persists under a change of simple class.
Equivariant approximation preserves the quotient degrees and eventually the finitely many leading numerators and denominators.
The kernel logarithms converge by the fixed support tail bound in C568, while bounded Gram moments give upper semicontinuity on the group side.
The full minor comparison and C567 (5) yield (4) for every indicated minor with the sum trace.
At rank zero the omitted-zero logarithm vanishes, and restriction to a subgroup of finite index multiplies this logarithm by the index, preserving the bound zero.

### The unitriangular example

The entry conditions survive multiplication and inversion on each finite set of indices because a nonintegral dyadic factor can enter a nonzero product only from the first row.
The shift and positive row scaling define an automorphism.
The adjacent integer transvections generate all internal ones by commutators, and the shifts give the last column at integer rows.
For any target column \(i\), commuting \(u_{-,j}(2^j)\) with \(u_{j,i}(1)\) for arbitrarily negative \(j<i\) gives all dyadics by taking powers.
Finite triangular elimination then shows that the three transvections and their shifts generate \(U\), so adjoining \(t\) generates \(B\).
The orbit of \(e_C\) generates the entire permutation kernel.

For two internal blocks agreeing on all earlier superdiagonals, multiplication on either side by a fixed block leaves their difference on the first differing superdiagonal unchanged.
In the kernel modulo the central coordinate the two vectors add, and multiplication by the internal triangular matrices leaves the first nonzero row position and last nonzero column position and their values unchanged.
The shift preserves all three index comparisons and scales dyadics positively.
This proves the displayed bi-order.
Finitely generated subgroups of \(U\) have a common finite index set, and powers at each first position add its coefficient.
Thus equal first positions give equal convex closures and distinct positions give strictly different ones.
Conjugation by \(U\) preserves each first position, while a nonzero shift moves every such position except the central one, where it acts by a nontrivial dilation.
Hence below the top cyclic jump \(J_0\) lies in \(U\).
Lifting finitely many generators to \(J_0\) gives a subgroup with finitely many convex subgroups, and taking preimages gives the same finiteness in its ordered quotient.

For any bi-order the sign of \(c^{-n}x\) for all integers \(n\), when \(c=[x,y]\) commutes with both entries, forces \(\lvert c\rvert^m<\lvert x\rvert\) for all \(m>0\) if \(c\ne e\).
A noncentral last-column element has a nonzero central commutator whose powers bound \(Z\).
For another noncentral \(1+X\) the prescribed maximal \(m\) exists by finite nilpotence.
Then \(YX=Y^2=X^2Y=0\) and \(XY\ne0\), giving the commuting commutator \(1+XY\) in the last column.
If this lies in \(Z\) its powers already bound \(Z\), and otherwise the previous case applies.
Outside \(U\) the displacement \((1-2^k)n\) is cofinal in both directions in the dyadics.
Thus all elements outside \(Z\) dominate it in absolute value.
The dyadic order is determined up to reversal and is Archimedean, so \(1<Z\) is a jump with \(J_0=U\).
In \(U/Z\) the nonzero commutator at \((0,n+1)\) commutes with its two inputs.
Its powers are bounded by the preceding element at \((0,n)\), giving strict descent of the principal convex subgroups in every such order.

For the positive choice \(u\) among \(z_1,z_{-1}\), let \(T\) be the skew Laurent ring with variable \(u\) over \(\mathbb C(K)\).
The right module \(T/(1-2u)T\) has a nonzero cyclic vector by additivity of degree width.
Right multiplication by \(u\) sends this vector to half itself, so all positive and negative powers reduce to scalars on it.
It spans a one-dimensional right coefficient space, giving a simple module.
The rational direction sending \(u\) to one has kernel \(K\) on \(H\), so the initial cyclic localization is \(T\) itself and the class survives.
The initial term is one and the width is positive.
The real part of the uniformly convergent logarithm series for \(1-e^{-i\theta}/2\) has mean zero, giving the positive logarithmic difference \(\log 2\).
The copy of \(U\) fixes \(u\), acts on the coefficient field and preserves the polynomial ideal and hence the class.
It normalizes \(H\) and preserves the restriction count at every cyclic stage, giving \(J_v/H=U/Z\).
Finally \(Z\) has no nonzero integer character, and the period of \(e_C\) under \(z_{2^{-i}}\) is exactly \(2^i\).
In any equivariant quotient with a common multiple \(2^jd\) of the finite periods, \(d\) odd, the choice \(i=j+1\) forces \(z_{d/2}\) to fix the image of \(e_C\).
Removing the integer translation gives the same conclusion for \(z_{1/2}\), precluding separation of the two basis elements even by such approximations.

### Sources and limits

I checked the cited project arguments at their uses and compared the findings below with the actual versions.
The unfiltered inputs for C620 v1, C621 v2 and C622 v1 matched the candidate hashes in R570, R574 and R572 respectively.
I accept Cohn's division-ring determinant at §7.10, pp. 494–495, and Hungerford's Theorem II.2.1 for the finitely generated torsion-free degree group.
The exception concerning the full abelianization of \(\mathrm{GL}_2(\mathbb F_2)\) has no bearing on the determinant rules used here.
I checked the comparisons with Oki and Campbell at statement level and reused the recorded inspections for the other inputs below.
The finite branching argument is the application of König's lemma identified in [R572](Yin_R_A0572_v1.md#sources-and-limits), with the choice of branch given directly here.
I found no remaining mathematical gap or unresolved source attribution at the inspected scope.
I did not re-audit the original external proofs or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0623_v2.md#decision-initial) | The open decision of 2026-12-14T15:28 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0623_v2.md#statement) | Local order hypothesis, both support restrictions, (3), (4), the countable alternative, equivariant quotients, subgroup and finite extension provisions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0623_v2.md#argument) | Whole proof, including the inner unit condition, preservation of whole fibers, the finite set of minima, the regular comparison and the example in every bi-order. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#statement) | Dieudonné determinant, elimination and first terms as in [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#finitely-many-jumps) | Convex closures by powers and real jump quotients as in [R468](Yin_R_A0468_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Ordered series, crossed multiplication, geometric inverses, and the [rank and prime bounds](../../claims/Yin_C_A0567_v1.md#statement) as in [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C572](../../claims/Yin_C_A0572_v1.md#argument) | Weights (5)–(9), the normalizer action, systems, signed summation and dyadic periods as in [R517](Yin_R_A0517_v1.md#finding), replacing the cyclic comparison. |
| [Finding](#finding) | [C620](../../claims/Yin_C_A0620_v1.md#one-denominator-for-all-powers) | Finite determinant comparison (7) with a fixed denominator for the systems of C622 as in [R570](Yin_R_A0570_v1.md#finding). |
| [Finding](#finding) | [C621 v2](../../claims/Yin_C_A0621_v2.md#statement) | Descent (3) under (U) for a polynomial in real degrees, with the prescribed lifts and no positivity assumed on the inner matrix ring, as in [R574](Yin_R_A0574_v1.md#finding). |
| [Finding](#finding) | [C622](../../claims/Yin_C_A0622_v1.md#statement) | First and third support conclusions, and sufficiency of the finite matrix test as in [R572](Yin_R_A0572_v1.md#finding). |
| [Finding](#finding) | [C622 test](../../claims/Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions) | Support under elimination, the power matrices and the comparison independently of the global chain condition. |
| [Finding](#finding) | [C569](../../claims/Yin_C_A0569_v1.md#the-value-of-a-nonunit-modulo-the-central-element) | Cyclic logarithm of the linear factor as in [R514](Yin_R_A0514_v1.md#finding), recomputed in the example. |
| [Finding](#finding) | [C623 v1](../../claims/Yin_C_A0623_v1.md#argument) | Revision comparison only, identifying the replaced use of C621 v1 and the new check of (U). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) | Specialization, convergence of kernel logarithms, upper semicontinuity, full minors and finite extensions as in [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C550](../../claims/Yin_C_A0550_v1.md#statement) | Surviving simple modules and positive ratios for the cyclic lattice in the example, under the coefficient specialization of C572. |
| [Finding](#finding) | [Coh06](../../literature/pdf/Coh06.pdf#page=518) | Cambridge 2006, §7.10, pp. 494–495, elementary transformations and diagonal determinant values over division rings. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76 for the finite rank real degree subgroup in C621. |
| [Finding](#finding) | [Oki23](../../literature/pdf/Oki23.pdf#page=18) | Proposition 3.8 of arXiv v2 for comparison with the cyclic factorization in C621. |
| [Finding](#finding) | [Cam17](../../literature/pdf/Cam17.pdf#page=1) | Section 1 of the notes of 30 March 2017, field comparison for the finite-rank determinant in C620. |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Cohn, Theorem 4.1 for ordinary complex series, giving the support calculation in C567. |
| [Finding](#finding) | [Actual division rings](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 and [Theorem 5.2](../literature/JZLA20/Yin_U001.md#key-induction) with the [recorded corrections](../literature/JZLA20/Yin_U001.md#source-corrections) in the realization used by C567. |
| [Finding](#finding) | [Affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity for units and the summed trace convention. |
| [Finding](#finding) | [Fourier conventions](../literature/Den09/Yin_U001.md#group-fourier-convention) | Single cyclic subgroup, Haar probability and invariance under reversal. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, sum trace and limits of the lower bound. |
