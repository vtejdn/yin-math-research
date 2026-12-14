---
author: Yin
---

# Independent review of path supports and the determinant bound for well-ordered chains of convex subgroups

## Finding

At 2026-12-14T15:26 UTC I independently reviewed for Yin the entire [C622 v1 candidate](../../claims/Yin_C_A0622_v1.md#decision-initial) dated 2026-12-14T15:18 UTC.
Its unfiltered Git blob hash was `de8ab99baa9ccca23a42cb95f0d7cfcfc197c2bf`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input, scope and notice of a parallel review of C621, without development dialogue, author defenses or prior findings on C622.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the supporting mathematics before reading the earlier project reviews and a format example.
After my initial check of the positive assertion of C621 I was alerted to a separate objection concerning descent without its hypothesis (1).
I checked that every successor step in C622 retains (1).

The proof establishes all three support assertions, the comparison (4) under the stated alternatives including the weaker countable condition, and the sufficiency of the finite matrix test for arbitrary right groups in the construction.
The last assertion leaves the test itself open in that generality.
This review gives no completion finding on A0006.

### Paths and the descending classes

The two right translates bounding a site give bounds in the reverse direction by multiplying by the respective inverse elements.
Composing bounds gives transitivity, and strict increase on \(z\Gamma\) identifies its intersection with the class of \(z\) as \(zL\).
Commutation makes each left letter an order automorphism of the class set.
After deleting the steps fixing their current classes, a proper subsequence comparison between two remaining words forces the longer one to end strictly farther along.
Indeed the first extra step is strict and every matched letter preserves the strict comparison.
The finite alphabet argument of C521 rules out infinitely many such words with fixed endpoint classes.
For uncompressed paths it rules out strictly descending endpoints even with weak advances.
This gives the well-ordering in (1), including the empty alphabet.

Only finitely many classes and letter transitions enter a fixed pair of endpoint classes.
At a limit subgroup the finitely many bounds, including the endpoint bounds, lie in a common proper convex subgroup.
If the propagated bounds on \(w x\) are \(o_D u^\pm\) and those on \(y g\) are \(o_D h^\pm\), then \(w x=y g l\) gives
\[
                (h^+)^{-1}u^-\le l\le (h^-)^{-1}u^+ .
\]
Convexity proves the second assertion without commuting these factors.

At a jump the discrete case follows by projecting the least occupied element in the fiber to obtain a lower bound.
In the dense case, right translation by \(h\) translates the cut defining \(p_C\) by \(\pi_L(h)\).
The lower approximations to the supremum and the upper bounds with projected degree strictly above it squeeze the translated cut to (5), even when the supremum is attained.
The steps fixing a class contribute a finite list of nonnegative increments.
For each fixed word of strict transitions only the multiplicities of strictly positive increments need to be bounded to obtain finitely many distinct sums below a given bound.
Subtracting \(p_D(y g)\) gives precisely the projection of \(l\) in (2).

For concatenation in (6), a successful intermediate class has all its prefixes available for each successful suffix, since that suffix permutes the classes.
Any child has its parent among the successful classes at the preceding level.
The nonempty prefix sets of siblings are disjoint, so a child equal to its parent precludes any other child.
After contracting the runs of equal sets, each vertex either has no successor or branches at a single finite level into finitely many children.
An infinite forest with finitely many roots would thus give a branch with infinitely many strict decreases.
The associated subsequence of nested classes contradicts the hypothesis on the prefix language.
A lost prefix set cannot recur, since any later occurrence has an ancestor containing it at every intervening level and the sets at one level are disjoint.
The stabilized finite prefix family therefore reduces the suffix tests to finitely many fixed starting sites.
This proves closure under concatenation even when a word has several decompositions.

If \(x\) remains in every target class, a successful word can use only letters preserving that class.
These alphabets decrease because a letter preserving a finer class preserves its containing class.
Otherwise at the first fixed level excluding \(x\) every successful path has a strict step, or there are no successful paths.
At each visited class at least one adjacent strict letter fails to preserve it, including at the terminal class by injectivity.
The induction thus uses strictly smaller alphabets.
Nested nonempty cosets give nested subgroups and nested classes at \(y g_n\).
Intersecting the stabilized endpoint sets with \(y\Gamma\) gives the desired stabilization, which passes to subsets and finite unions.

### Successor and limit subgroups

Conjugation on the well-ordered chain fixes every member, so the quotients used at the successor stages are groups with their induced orders.
The first coefficient of a product introduces only an automorphism preserving \(v\) and a factor in \(S^\times\).
Applying the matrix hypothesis to a unit and its inverse gives zero on that factor.
An increasing automorphism of a jump quotient preserves finiteness below by pulling back a group upper bound for any real cutoff.
Left translations change the coset representative in (2), and right translations reduce to conjugation and left translation.

At a limit \(L\) the condition at \(g=e\) places each support in a proper convex subgroup.
Conversely, when a coset of a larger subgroup meets a support in a smaller subgroup, it contains the identity.
Its translated support projects to a single jump degree, or at a limit lies together with the translating element in a common proper subgroup.
The lower cosets meeting the support can be read inside the smaller subgroup.
This proves the directed union assertion.
A finite matrix has a common lower stage, and elimination there computes fullness and the same determinant value in every larger division ring.

For a jump \(N<L\), the lower restrictions are exactly the restrictions within the separate \(N\)-cosets after choosing lifts.
Their well-orderings combine with the projection finite below to give a well-ordered support.
For a fixed projected product there are only finitely many pairs of projected degrees because the two projections have lower bounds and are finite below.
In each resulting fiber one has products of lower supports up to translations and order automorphisms.
This proves closure of the support sets under products independently of any cancellations of coefficients.
The new factors are homogeneous units over \(R_N\) and conjugation by a lift preserves both lower rings and the first-coefficient value.
The iterated value thus agrees with the original one.

I checked case 2 of C621 v1 at unfiltered blob `43f42bb9d21ab0ece5fd555ae9c8c9cbab5c411b` under its hypothesis (1).
Truncation above the negatives of the least inverse degrees changes the matrix by a relative perturbation of strictly positive order.
The finite Gaussian calculation on the resulting polynomial uses supports contained in translates of finitely generated positive monoids.
After cancellation, the first crossing of the new minimum gives only finitely many excesses by finiteness below.
Preserving the signs of those generators under the change to a lexicographic order preserves the least terms and the coefficient identities for inverses.
In the cyclic calculation the retained columns of the initial \(b\)-level section and the retained rows of the trailing \(b\)-level section are independent in their respective full triangular blocks.
The trailing choice changes only by a coefficient automorphism.
The resulting full minor therefore has value \((n-b)\widehat\nu(D)+c_L+c_V\), including empty boundary blocks.
Nonnegativity for these minors gives the desired inequality by letting \(n\) increase and then iterating through the finite lexicographic chain.
In C622 the initial instance of (1) is C572 (9), and induction supplies it thereafter.
No assertion of descent after dropping (1) enters this argument.

At 2026-12-14T15:28 UTC I also compared [C621 v2](../../claims/Yin_C_A0621_v2.md#decision-initial), unfiltered blob `c8b6aa6772b71ee08c66b31e8334792ee988cd4a`, with v1 and rechecked the same use of case 2.
The new unit condition (U) follows at every stage from (1) on units and their inverses.
In particular it applies to the inner coefficient ring at the next jump, even when that ring is itself a ring of series.
The positive assertion and its finite section and change of order arguments are unchanged.
Thus v2 supplies exactly the same input to C622.

### The site space and the two eliminations

I checked C572 (5)–(9) before any use of cyclicity of \(J_v/H\).
The finite index in the restriction weight cancels the multiplicity of the transported summands on induction.
At the chosen lattice the resulting weight detects exactly \(H\cdot P\).
At a larger lattice the possible orbits are represented among the finitely many induced factors, and the common factor criterion puts each orbit stabilizer inside \(J_{[P]}\).
The ratio fixes the possible dilation for each contributing class, and the index in C572 (7) gives finite support in (8) there.
Clearing the denominators of value zero and triangularizing over one cyclic stage gives both the matrix inequality and the inverse criterion in C572 (9).
The lifts in \(J_v\) preserve \(S'\) and \(v\), and the section factors belong to \(H\).

The order on \(J_v/H\) is induced from \(J_0/H_0\).
The power bounds for a positive element give the same principal convex subgroup after intersection with any ordered subgroup.
Taking unions gives all its convex subgroups this way, so the chain is well ordered under (3).
On \(B/H_0\) the left action has weak advances for positive letters, and right translation by the normalizer quotient is free and increasing in each variable.
For the product support in (7) any sequence of distinct pairs has a subsequence nondecreasing in both coordinates, hence with strictly increasing endpoints.
This gives well-ordering and finite multiplicities for right multiplication.
The part of (7) in \(y\Gamma\) has degrees \(A(P,x,y)A\), because \(w x\gamma\in y\Gamma\) forces \(w x\in y\Gamma\).
The empty alphabet gives the converse inclusion of all allowed series, so a single orbit gives exactly the finite coordinate pair required in C620.

Fixed left translations conjugate the path letters.
After site diagonal inversion a path in the full or compressed inverse adds only strict moves from one finite alphabet.
The subsequence argument of C525 applies also to nondecreasing starting sites, giving finitely many contributions at a site even for an infinite input.
These operations preserve \(W'\), and preserve \(V'\) when the diagonal inverses are over \(S'\).
C567 (1) applied to a nonzero rational expression and its inverse gives the ambient isomorphisms on \(W'\).
The polynomial maps preserve \(V'\) since their coefficient changes belong to \(S'\).

Off the exceptional orbits the diagonal inverses lie in \(S'\) by C572 (8)–(9).
Eliminating \(U\) therefore uses pair isomorphisms, with the remaining finite block \(D\) full by ambient invertibility.
An empty exceptional union gives value zero.
Every correction through the complement strictly advances the site.
Within one orbit the constant block over \(F\) is invertible, so following its pivot choices gives scalar inverses of degree zero and the same determinant value as the constant.
The inverse has only nonnegative degrees and cannot move a site backward.
Consequently each further Schur correction between remaining orbits still advances strictly, even for interleaved orbits.
This proves (8) with the indicated representatives and no convexity requirement on individual orbits.

For the pivot systems C567 (1) gives identity constant term for \(L_+\) in quotient degrees, so after the row translation the constant Schur complement is \(ab\ne0\).
Deleting positive letters outside the conjugate convex subgroup keeps exactly the terms of the normalized restriction, since a product of nonnegative elements dominates every factor.
This gives C572 (11) with positive sign.
The shear systems have the same diagonal values on both sides by triangularity.
In C620 the full combined system has diagonal \(Q_i\), and the auxiliary system has diagonal \(P_i\) and negative identities.
Successive substitution gives the product of the Schur complements in the required order.
Only that product, the polynomial matrix, must preserve \(V'\).
Hence C620 (4) gives C572 (12).

### Summation and the range of the bound

After transport to a common positive ratio and induction to one lattice, the weight chosen at that lattice counts a signed orbit multiplicity with factor \(v_L(P)[J_{[P]}:J_v]>0\).
The logarithmic weight is constant on the orbit, and zero ratios contribute zero.
The least coset term of each upper restriction equals the lower restriction, so the sum of the jump differences telescopes over the finitely many jumps of the presentation letters.
This yields the first inequality in (4), using C568 at the other jumps.

At a restricted jump the positive power bounds recover the ambient upper group.
A dilation trivial on the nonzero restricted quotient is trivial on the ambient quotient.
The induced map of the smaller normalizer quotient into \(J_0/H_0\) is therefore an order embedding, giving inheritance of (3).
For the weaker countable assertion the hypothesis is imposed directly on every required \(J_v/H\).
There is no need to transfer the stabilizer of a chosen weight to a subgroup.

The finite support data for a matrix and its kernel coefficients suffice for subgroup restriction, with the same regular traces.
In the equivariant quotients the leading numerators and denominators in a finite elimination survive eventually along with their translates.
The uniform logarithmic tail in C568 (9) gives convergence on the kernel separately for the numerator and denominator.
For the group matrix, bounded Gram moment convergence and regularization from above give the requisite upper semicontinuity of the ordinary logarithm.
Clearing the crossed product coefficients adds the same logarithm times the size on each side.
For the integral assertion the full minor has the same positive rank as the original matrix, so the spectral comparison of C568 applies with zero omitted.
C567 (5) gives the residue rank bound for each such minor.
Rank zero contributes zero, and restriction to a subgroup of finite index multiplies the summed matrix trace by that index.
The finite extension conclusion concerns the lower bound zero.

### The restricted test on the full series

I checked the finite-rank proof of C620 v1 at unfiltered blob `645595b95ff042ed979edb5c1bac4f6006454759`.
The determinant of an invertible finite-rank perturbation of the identity is computed on any finite-dimensional subspace containing the difference image, since enlargement adds only an identity on the quotient.
The shear identities on such subspaces require no sign assumption.
The sign checks enter at the finite matrices in C620 (5) and (7), including the inverse comparison of two pair isomorphisms.

Composition in (9) replaces \(P^*bQ^*c\) by a subset of \((P\cup bQb^{-1})^*bc\).
The positive alphabets stay finite, and a unit vector at a chosen orbit representative gives the required supports (1) for the corresponding column.
The comparison replacing \(A_1\) by \(I+B_1U^{-1}C\) has identity Schur complement.
Its inverse uses only the compressed inverse and the two shears, and the difference factors through the exceptional coordinates by \(D-I\).
The inverse of \(D\) is a corner of the full inverse.
Row translations, direct sums and finite triangular substitution preserve these support bounds in both directions for the required isomorphisms.

For a finite factorization \(U_1 Z\), the identity \((I+ZU_1)^{-1}=I-Z(I+U_1Z)^{-1}U_1\) gives the inverse support bound at C620 (5).
For \(P-P_0=U_1 Z\) the same identity gives \((I+ZP_0^{-1}U_1)^{-1}=I-ZP^{-1}U_1\).
The off-diagonal blocks of the transformed system are \(-BP_0^{-1}U_1Z\) and \(-U_1ZP_0^{-1}C\).
Inserting C620 (8) between them gives admissible outer factors and this fixed finite denominator, with identities for the other finite factorizations.
The external inverse is a corner of the inverse full system, so the automorphism in C620 (6) and its inverse both obey (9).

For that automorphism write \(T^m=I+U_1(D_1^{-1}ZS_m)\).
Interchanging the two factors gives \(D_1^{-1}(D_1+M_m)\).
The inverse after interchange is \(I-D_1^{-1}ZS_m T^{-m}U_1\), giving exactly the final inverse formula of C622 after right multiplication by \(D_1^{-1}\).
Thus both matrices in the test have the stated support bounds for each \(m\), and forward admissibility places \(D_1+M_m\) over the smaller ring.
The resulting lower bound for \(m\delta(T)\) is \(-\nu(D_1)\), independent of \(m\).
No uniform support bound in \(m\) or admissibility of \(T^{-1}\) is required.

### Sources and limits

I checked the supporting arguments at their uses and compared them with the findings below.
For attribution I checked [Powell, Theorem 1, p. 49](../../literature/pdf/Pow12--arxiv-v1.pdf#page=1) with equality as the order on a finite alphabet and the finite branching principle in [Hirschfeldt, author manuscript, Definitions 3.1–3.2, pp. 28–29](../../literature/pdf/Hir14--author.pdf#page=28).
The latter is König's lemma applied after adding a root to the contracted forest.
C521 proves the needed word comparison and C622 gives the branch argument directly.

I accept [Cohn, Cambridge 2006, §7.10, p. 494](../../literature/pdf/Coh06.pdf#page=518) with the [conventions on pp. xvi–xvii](../../literature/pdf/Coh06.pdf#page=18) for the determinant over division rings.
The exception for the full abelianization of \(\mathrm{GL}_2(\mathbb F_2)\) has no effect on the determinant rules used here.
I checked [Hungerford, II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) for the torsion-free finitely generated group of retained real degrees.
I checked [Oki, arXiv v2, Proposition 3.8](../../literature/pdf/Oki23.pdf#page=18) and [Campbell, 30 March 2017, §1](../../literature/pdf/Cam17.pdf#page=1) as comparisons for the cyclic factorization and finite-rank determinant respectively.
The actual calculations are given in C621 and C620.
I reused the recorded source inspections below for the ordered series foundation, analytic division closure and trace formulas.
I found no remaining mathematical gap in the inputs used by C622.
I did not re-audit the external proofs, review the additional descent assertion of C621 or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0622_v1.md#decision-initial) | The open decision of 2026-12-14T15:18 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0622_v1.md#statement) | All three support conclusions, (4) with (3), the weaker countable case, the equivariant and subgroup provisions and the sufficient matrix test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0622_v1.md#argument) | Whole proof including (5)–(9), the forest of prefix sets, the two stages of induction, both eliminations and the forward and inverse supports for every power. |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite alphabet subsequence comparison as in [R464](Yin_R_A0464_v1.md#finding). |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#finitely-many-jumps) | Real jump quotients, power bounds and intersection with ordered subgroups as in [R468](Yin_R_A0468_v1.md#finding). |
| [Finding](#finding) | [C525 on sites](../../claims/Yin_C_A0525_v1.md#the-modules-on-ordered-cosets) | Ordered product supports, finite multiplicities, projections and right actions. |
| [Finding](#finding) | [C525 on elimination](../../claims/Yin_C_A0525_v1.md#solving-away-the-other-cosets) | Full and compressed path inverses and successive elimination of interleaved orbits. |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#statement) | Realized series, positive presentations with identity constant, regular ranks and the residue estimate (5) as in [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#statement) | Other jump alternatives, finite telescoping, subgroups, equivariant quotients, full minors and the finite index bound as in [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C572](../../claims/Yin_C_A0572_v1.md#argument) | Weights through (9), site diagonals, pivot and shear systems, (11)–(12) and the signed orbit sum as in [R517](Yin_R_A0517_v1.md#finding), with the cyclic comparison replaced here. |
| [Finding](#finding) | [C620](../../claims/Yin_C_A0620_v1.md#statement) | Comparison under (1), (2)–(4) and the use of (5)–(9) for the restricted finite test, with [R570](Yin_R_A0570_v1.md#finding). |
| [Finding](#finding) | [C621 v1](../../claims/Yin_C_A0621_v1.md#statement) | Case 2 under (1) only, including the rings finite below, their leading values and positivity for full square matrices over those rings. |
| [Finding](#finding) | [C621 v2](../../claims/Yin_C_A0621_v2.md#statement) | Same positive assertion in case 2 under (1), with (U) automatic at every stage. |
| [Finding](#finding) | [C621 v2 argument](../../claims/Yin_C_A0621_v2.md#argument) | Checked the unchanged proof of positivity for the application at a successor jump, including the inherited value on units. |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Commutative coefficient foundation for the support calculation extended in C567. |
| [Finding](#finding) | [Hughes-free uniqueness](../literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 in arXiv v4 for C567 with the [source corrections](../literature/JZLA20/Yin_U001.md#source-corrections). |
| [Finding](#finding) | [Actual closure](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 for locally indicable groups and subfields of the complex numbers. |
| [Finding](#finding) | [Affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity on units and the summed matrix trace in the analytic comparison. |
| [Finding](#finding) | [Fourier conventions](../literature/Den09/Yin_U001.md#group-fourier-convention) | Kernel logarithms and invariance under inversion of the torus coordinates. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, unnormalized trace and scope of the restricted result. |
