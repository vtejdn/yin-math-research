---
author: Yin
---

# Independent review of a change of order for one determinant comparison

## Finding

At 2026-12-14T16:56 UTC I independently reviewed for Yin the entire [C629 v1 candidate](../../claims/Yin_C_A0629_v1.md#decision-initial) of 2026-12-14T16:52 UTC.
The unfiltered Git blob was `58ddeee35741b3125a51ed44fac37e4bd3f3b6e9`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and their source evidence before consulting the supporting project findings and a format example.

The proof establishes (3) in the original order under the stated alternatives, including the individual stabilizer version and the example.
I found no mathematical gap.
This gives a sufficient condition for the two bounds and leaves the unrestricted lower-bound questions in A0006 open.

### Finite signs and full series

For a fixed translate \(b_j\), every letter inserted into a word strictly increases its product, even after right multiplication by \(b_jd^{-1}\).
The words passing the strict test form an upward closed set whose minimal elements are an antichain, finite by C521.
Every passing word contains one by finite descent.
Writing \(p_i=a_1\cdots a_i\), with \(p_0\) the identity, the factorization is
\[
     w_0a_1w_1\cdots a_lw_l b_jd^{-1}
       =\left(\prod_{i=0}^l p_iw_ip_i^{-1}\right)p_l b_jd^{-1}.
\]
All letters in the conjugated blocks are positive, and the final factor is positive by the test on the witness.
The empty witness is allowed.
The leading degree itself uses the empty product in \(Q^*\), also when no word passes the strict test.
This argument only bounds the support, so arbitrary omissions or cancellations above \(d\) cause no difficulty.

For products one has \(P^*bR^*c\subseteq(P\cup bRb^{-1})^*bc\).
Inversion after removing the leading monomial on the right uses only products of nonempty positive words in \(Q\).
The inverse monomial on the left translates this bound by conjugating the alphabet.
The finite coefficient sums and the well-ordering follow from the support calculation in C621 v2.
For a fixed elimination keep the recentered alphabets of every nonzero series occurring in the scalar operations, including the inputs and pivots.
Preserving those signs keeps each support well ordered with the same minimum.
Products then sum over exactly the same pairs of degrees, with the same action and cocycle.
This preserves both identities for each inverse and every zero test.
Thus elimination preserves the full series of every pivot.

### One power and the first coset

In the finite list of C624 a term of positive ratio \(a\) can contribute to the chosen ratio \(a_*\) only at dilation \(a/a_*\).
At that dilation the transported lattice is contained in \(L\).
The counts of C628 (4) are positive on \(P\) and after normalization read the indicator of \(H\cdot P\) there.
Detection at larger lattices excludes all other dilations.
The criterion for invertibility over each \(S'\) therefore fixes the exceptional orbits before the choices of \(f\), direction extension and cyclic stages.
The comparison inverses on the ambient spaces and the finite factors can be fixed accordingly.
The one denominator in C624 (6) costs \(w_P\) once, and the forward powers contribute \(m(w_Q-w_P)\) before any outer positivity argument.
The same fixed maps give C624 (7) by the geometric inverses with intermediate projections and the finite product bound above.
Thus both (5) and the original support estimate are available in the required order of choices.

Since \(U\le W\), the restriction in C627 (5) to the convex subgroup \(W\) loses no term.
The finitely many resulting alphabets and translates give a single \(\Delta\) for the matrix.
The subgroup \(U_1\) normalizes \(H_1\) because it lies in both \(U\) and \(\Delta\).
Lifts of \(\Gamma_1\) with degrees in \(U_1\) preserve the two division rings defining \(F_1\) and have factors in \(H\) of degrees in \(H_1\).
Different outer degrees have disjoint full supports.
Removing a lift from a nonzero component therefore leaves support in \(H_1\) and a coefficient in \(F\), hence in \(F_1\).
Changes from the original lifts are units of each \(S'\) with value zero.
This proves the coefficient assertions without any assertion about the division closure of a smaller group.

In the new order an element on the finite list is either strictly positive in the image or positive in the unchanged kernel order.
The latter is invariant under conjugation by \(\Delta\), so the lexicographic order is bi-invariant.
Since \(H_1\le V\), convexity in the original order on \(V\) and convexity of \(V\) in the new order give convexity of \(H_1\) in \(\Delta\).
For either order, expansion of \(F_1((\Gamma_1))\) into \(E((\Delta))\) is injective by disjoint cosets.
Well-ordered outer supports with well-ordered fibers give well-ordered full supports, and conversely restriction to each interval and projection onto the ordered cosets preserve well-ordering.
Finite convolution sums agree under this expansion.
The same pivots can thus be computed in each smaller division ring.
Their least full degrees select the same first cosets, and all terms in each such coset are unchanged.
Removing the same lift recovers the same element of \(F_1\) since the internal order is unchanged.
This is the coefficient to which \(v'\) applies in (5).

### Positivity on the kernel

For each \(D_l\) separation in (2) gives the full dual on \(\mathbb Q\chi_0(D_l\cap H_0)\cap\mathbb Q L\) by taking nonzero integral multiples in the degree subgroup.
Finite rational combinations preserve the common divisor bound by multiplying the individual bounds and the scalar denominators.
Thus the prescribed \(\psi\) extends as in C628 (3), also for a zero intersection.
The test uses the original periods, which cover the periods for \(H_{*,0}\) in C628.
Its bound on the stabilizer orbit times the multiplicity therefore applies at each \(l\).
The discrete limit on \(F_{A_*}\) has a common denominator for this \(l\), which may vary with \(l\).

The normalized weights at a larger lattice are nonnegative on simple classes and sum with multiplicities to one on the induction of \(P\).
Every detected class is an \(H\)-translate of such a constituent.
Thus the sum of absolute multiplicities of any fixed divisor bounds all its values.
The countable \(F_0\) contains the changed coefficients because it contains \(H\).
The two diagonal subsequences exist on \(F_0^\times\), and their limits are invariant homomorphisms vanishing on \(H\).
The new lifts preserve \(F_2'\) and \(S_2'\), and their factors are units there.
The entries of \(D_m\) use the intersection over all indices before extraction.
The finitely many first coefficients of its fixed pivots lie in \(F_2'\), so (5) passes through both limits.

The group \(Y\) is the kernel of the induced ordered projection from \(\Gamma_1\) onto \(f(U_1)\).
The product bound and conjugation invariance of \(V\) and its order give the subring and invariance assertions for \(R_Y\).
Lifts over \(U_1\cap V\) and their inverses have singleton full supports and coefficients in \(H\) of degrees in \(H_1\).
They give units of \(R_Y\) of value zero.

Fix any full square \(D\) in (6).
All its full supports lie in \(D_l\cap U_1\) for every sufficiently large \(l\), since a finite list of letters and translates in \(V\) suffices for this matrix.
Use the image of \(D_l\cap U_1\) in \(Y\) and lifts with degrees in that intersection.
Their factors have degrees in \(D_l\cap H_0\), hence belong to \(H_*\).
The changed coefficients are in \(F_0\) and every \(S_{l,i}\), with full degrees in \(D_l\cap H_0\).
For each such coefficient \(x\), write \(xd=a\) with \(a,d\in T_\Xi\) and \(d\ne0\).
A homogeneous right translation puts a nonzero term of \(d\) in degree zero.
Since the degrees of \(x\) lie over \(A_*\), retaining the \(A_*\)-parts gives \(x d_{A_*}=a_{A_*}\) with \(d_{A_*}\ne0\).
This uses the original internal order and gives \(x\in F_{A_*}\).
C628 (8) now places \(x\) in \(S_*\) by the single right ideal generator independent of \(i\).

The changed lifts normalize \(S_*\) and preserve \(v_*\) because they are in \(J_*\) and preserve the rational degrees.
Eliminating in the common larger series ring over \(F\) gives the same fullness and pivots over the two subrings of definition.
The first coefficients in these coordinates belong to \(F_0\cap F_{A_*}\), where \(v_l=v_*\) by eventual constancy.
The right Ore, principal ideal and zero value criteria of C628 thus allow the discrete calculation in C624.
Every strict enlargement of the constant column module decreases a nonnegative minor value in the fixed discrete group for this \(l\).
This gives nonnegativity for \(v_l\), with the change of lifts costing zero.
Taking the second limit on the fixed pivots of \(D\) gives (6) with one \(v\) for all these matrices.
Only the starting index in \(l\) depends on \(D\).

### Ordered image and logarithmic bounds

Regrouping by the convex normal subgroup \(Y\) preserves the full division ring and the successive first values by the same ordered interval argument.
The new factors and inverse factors are the units over \(U_1\cap V\) checked above.
For one outer degree, removing its representative translates the bound in \(\Delta\) and places the retained support in \(V\).
C627 (5) applies in the new order to this convex kernel, so each resulting coefficient belongs to \(R_Y\).
Projection of the original alphabets drops only identity images and gives positive letters in \(f(\Delta)\).
The outer degrees lie in \(f(U_1)\), so C627 (2) applies with ambient group \(f(\Delta)\), subgroup \(f(U_1)\), trivial lower subgroup and coefficient hypothesis (6).
This includes a trivial image or trivial \(Y\).
The resulting inequality \(w_P+m(w_Q-w_P)\ge0\) for every positive integer \(m\) forces \(w_Q\ge w_P\), even though all auxiliary orders and limit weights may depend on \(m\).

The normalized indicator and the stabilizer \(J_*\) count each signed multiplicity on the transported orbit once in C624 (5).
Logarithmic weight is constant on that orbit and induction preserves its total.
Summing the finitely many nonzero contributions telescopes the normalized pivot restrictions from \(K\) to \(G\) in the original order.
For a subgroup, comparisons of powers identify the restricted jump by intersection and fixing a nonzero restricted degree forces the ambient dilation to equal one.
The new hull lies in \(W\), and each required \(\Delta\) can use its original \(f\), with unchanged tested degree subgroups and a subset of the periods.
The individual stabilizer variant imposes the test directly at the countable comparisons.

On the separating equivariant quotients the hypotheses apply to the actual quotient actions.
The finite leading numerator and denominator tests in C568 preserve fullness and specialize the first coefficient eventually.
The uniform logarithmic tail for fixed term count and height gives convergence on kernel fractions.
Regularizing the logarithm on the common bounded Gram spectra gives upper semicontinuity on \(G\) in the required direction.
Clearing coefficients changes both sides equally because \(x\mapsto\ell_K(c(x))\) kills the monomial factors and is invariant under the action.
For \(r>0\), embedding the input coordinates of \(A\) in those of \(X\) can only increase the output norm when all rows are kept.
The spectral subspace comparison in C509 and equality of the two ranks therefore give \(\mathcal P_G(X)\ge\ell_G(A)\).
C567 (4)–(5) give the finite sum of residue losses for every such minor.
Rank zero contributes zero, and restriction to a subgroup of finite index multiplies the summed logarithm by that index, preserving nonnegativity.

### The example

The simultaneous shift preserves \(2^{i-j}\), and the commutators \(z_{2^{i-j}}\) generate the dyadic center.
The Magnus order first, the shift and vector comparisons next, and the central order last are invariant under conjugation.
At a first nonzero position above the center, the integer coefficient is additive on the subgroup vanishing at all earlier positions.
Powers of any two positive elements with that position bound one another, giving cyclic jump quotients.
The bottom dyadic jump has trivial dilation throughout \(B\).

In the Magnus expansion, truncation through degree \(l\) preserves multiplication modulo terms of degree greater than \(l\).
The commutator of two units whose differences from one start in degrees \(i,j\) differs from one only in degrees at least \(i+j\).
Thus the truncation image is nilpotent of class at most \(l\), with the induced coefficient order.
Taking \(l\ge1\) at least as large as each first differing degree among the finitely many nontrivial free projections keeps their signs.
The other positive elements have nonnegative image in \(L_*\).
This metabelian factor is convex normal, so the target lies in \(\mathcal C\).
Every finitely generated subgroup of \(D_*\times N_l\) projects into a cyclic dyadic subgroup, and its intersection with \(D_*\) is cyclic or trivial.
Integral characters therefore suffice in (2) for every action.

In the permutation action \(z_{2^{-i}}^n\) fixes \(e_C\) exactly when \(n2^{-i}\in\mathbb Z\), giving period \(2^i\).
Any nonzero rational direction on \(D_*\) has unbounded powers of two in its denominators.
A convex starting subgroup with nonzero free projection contains the finitely generated \(\widetilde L_*\), testing the entire dyadic group in C628 (1).
In a quotient satisfying that test the period of the image of \(e_C\) under \(z_{2^{-i}}\) divides \(2^i\).
Each such period therefore divides some denominator of the same nonzero direction, so the common divisor bound forces them all to divide a fixed \(2^j\).
Taking \(i=j+1\) forces the two specified basis vectors to agree in the quotient.
For zero free projection the tower intersected with \(F_2\) would start trivially and reach \(F_2\) by extensions and directed unions of groups excluding free pairs.
This contradicts the normal subgroup argument of C628, which also excludes C627 (4) since the free factor survives every allowed lower subgroup.
The width-one factor \(1-2z_1\) gives a one-dimensional simple with logarithmic weight \(\log 2\) by the cyclic Haar integral.
The copy of \(B\) fixes \(z_1\) and preserves the coefficient ring, giving the whole stabilizer also after the indicated quotients.
These distinctions concern the specified tests for this order.

### Sources and limits

I checked the cited project arguments at their uses and compared them with the supporting findings below.
For C521, C621 v2, C624, C625, C627 and C628 I reproduced the reviewed candidate hashes in memory by removing the later decision selections.
For C567 and C568 I checked the corrected equation references, orbit indexing and homomorphism in the denominator calculation against R512 and R513.
I checked [Powell, Theorem 1, p. 49](../../literature/pdf/Pow12--arxiv-v1.pdf#page=1) for Higman's lemma with equality on a finite alphabet and [Ara and Dicks, 31 March 2006, Theorem 2.11 and remarks 2.12, p. 6](https://mat.uab.cat/~dicks/PowerSeries.pdf#page=6) for the Magnus embedding over the integers.
These identify the results proved directly in C521 and C568.
I checked [Cohn, Cambridge 2006, §7.10, p. 494](../../literature/pdf/Coh06.pdf#page=518) for the Dieudonné determinant and used the [conventions checked in R570](Yin_R_A0570_v1.md#the-determinant-and-the-choice-of-comparison).
Only the determinant modulo multiplicative commutators is needed.
I accept the other source inputs below at their recorded scopes, including the [JZLA20 clarifications](../literature/JZLA20/Yin_U001.md#source-corrections).
I found no unresolved source or attribution issue for these uses.
I did not re-audit the original external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0629_v1.md#decision-initial) | The open decision of 2026-12-14T16:52 UTC at the recorded blob and its inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0629_v1.md#statement) | Conditions (1)–(2), both bounds in (3) for the original order, mixed alternatives, individual stabilizers, subgroups, equivariant quotients, rank zero and finite extensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0629_v1.md#argument) | Whole proof including (4)–(6), finite signs, regrouping of full series, both limits, kernel and image inequalities, summation and the example. |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite minimal words for the insertion test, with [R464](Yin_R_A0464_v1.md#finding). |
| [Finding](#finding) | [C621 v2](../../claims/Yin_C_A0621_v2.md#series-operations) | Geometric inversion, first values, lift changes and the finite change of order as a model, with [R574](Yin_R_A0574_v1.md#finding). |
| [Finding](#finding) | [C624](../../claims/Yin_C_A0624_v1.md#testing-one-power) | Discrete coefficient calculation, fixed comparison data, (5)–(7), full supports, signed sums and Magnus order, with [R575](Yin_R_A0575_v1.md#finding). |
| [Finding](#finding) | [C628](../../claims/Yin_C_A0628_v1.md#extending-from-a-later-cyclic-subgroup) | Direction extension, normalized counts and bounds, discrete limit, localization, two subsequences, restriction and free pair exclusion, with [R579](Yin_R_A0579_v1.md#finding). |
| [Finding](#finding) | [C627](../../claims/Yin_C_A0627_v1.md#statement) | Class operations, (2), (4)–(5), convex regrouping and the nilpotent and metabelian cases, with [R578](Yin_R_A0578_v1.md#finding). |
| [Finding](#finding) | [C625](../../claims/Yin_C_A0625_v1.md#a-central-extension-and-a-shift) | Central extension, simultaneous shift and the lower factor order, with [R576](Yin_R_A0576_v1.md#finding). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) | Telescoping, jump restriction, equivariant approximation, full minors and finite extensions, with [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#statement) | Crossed series, regular rank, first coefficient convention and prime losses, with [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal-rank spectral subspace comparison used through C568. |
| [Finding](#finding) | [C623 v2](../../claims/Yin_C_A0623_v2.md#an-example-with-an-infinite-decreasing-chain-in-every-order) | Linear factor, logarithm and stabilizer through C628, with [R573](Yin_R_A0573_v1.md#finding). |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Coh06b, Theorem 4.1 on bi-ordered groups for the support rules extended to crossed series in C567. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | arXiv v4, Theorem 5.2 and [Corollary 6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof) for Hughes-free uniqueness and the analytic division closure on locally indicable groups in C567. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5–2.6 for affiliated logarithms and products with the summed matrix trace. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar logarithms on the free abelian support groups, including the cyclic integral. |
| [Finding](#finding) | [Dob17](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Theorem 1.1, p. 484 for fixed term count and height in C568. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Definition 14.14 and Theorem 14.18 on the omitted-zero convention and finite index. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and limits of the result for the full questions. |
