---
author: Yin
---

# Independent review of local denominator bounds at an ordered jump

## Finding

At 2026-12-14T16:47 UTC I independently reviewed for Yin the entire [C628 v1 candidate](../../claims/Yin_C_A0628_v1.md#decision-initial) of 2026-12-14T16:42 UTC.
Its unfiltered Git blob hash was `f041144df0474eb22f8e3f7027df27268a3f55c0`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and their source evidence before consulting the supporting project reviews and a format example.

The proof establishes both bounds (2) with the local alternative (1), including the stated tower, the finer sufficient condition for the individual countable comparisons and the example.
I found no mathematical gap.
The general lower bounds of A0006 remain open in this argument.

### Extension and detection

Every nonzero vector in \(\mathbb Q A_\Delta\cap\mathbb Q L\) has a nonzero integral multiple in \(A_\Delta\).
Thus the common annihilator of the restricted functionals in (1) is zero, giving the full dual of this finite dimensional intersection.
The reduced denominator of a finite rational combination divides the product of the separate denominators and those of the fixed scalars.
Its greatest common divisor with any tested period is therefore bounded by the product of the individual bounds and the scalar denominators.
The combination agreeing with \(\psi\) on the intersection extends jointly with it, including when the intersection is zero.
Adding \(\mathbb Z\) leaves the denominators unchanged and ensures every starting lattice degree is present in \(A_*\).

The skew Laurent calculation in C549 uses disjoint homogeneous supports, supplied here by the order on \(B\) and the coefficient field \(\mathbb C(K)\) as in C568.
No order on \(G\) is needed.
For cyclic \(D\le D_1\), inducing from \(T_D\) to \(T_{D_1}\) and restricting back gives one transport per coset, by the inverse of its lift.
When \(C_i\le D\), further restriction preserves the sum over \(\mathcal O_i\) on each copy because the lifts lie in \(H\le J_*\).
The factor \([D_1:D]\) cancels the index change in (4).
A common enlargement of any two choices therefore gives the same value.
Exactness, the product sequence for polynomial cokernels and common right multiples give the asserted homomorphism, zero on homogeneous group units and coefficient units.
The finite lattice localization and coefficient extension in C572 are exact, and their compatibility on principal quotients gives compatibility on the divisor group.

At \(C_i\) the image induced from \(P\) contains \(P_i\), giving positive integral \(u_i(P)\).
Any detected factor gives \(jP_i\) on restriction at \(C_i\), hence \(jP_0\) on further restriction to \(C_0\).
The original C572 count for \(jP_0\) thus detects the input even before the auxiliary induction.
Since \(jP\in H\cdot P\), C572 (6) gives precisely the required containment at every larger lattice.
At \(L\) normalization and invariance give the indicator of \(H\cdot P\).
At a larger lattice the weights of the constituents induced from \(P\), counted with multiplicity, sum to one.
Every detected class is a transport of one of them with the same weight, so the sum of absolute signed multiplicities of any fixed divisor bounds its value uniformly.

### Fixed comparisons and the discrete limit

In the finite list of C624 a term of ratio \(a\) can contribute only at dilation \(a/a_*\), where \(a_*>0\) is the transported ratio of \(P\).
The transported lattice then lies in \(L\), so the normalized indicator suffices even for signed cancellations.
For each fixed induced class the successful transports after this dilation form at most one orbit \(J_*k\) under left multiplication.
The exceptional site orbits are fixed because the zero value criterion for full matrices over each \(S_i\) follows from the injection of polynomial cokernels and triangular reduction in C572.
The inverse on the complementary sites preserves the smaller module, while the actual maps and chosen orbit coordinates in the ambient space stay fixed.
The finite determinant interchange of C620 (5) and the single denominator in its (8) cost \(w_P\) once.
The two finite rank shears have value zero and the forward powers contribute \(m(w_Q-w_P)\) by the equality in C620 (7).
This gives (5) before any outer positivity assertion.
The support bound of C624 (7) uses the same fixed maps, including the compressed positive inverses.

For \(i\ge j\), induction of each counted factor at \(C_i\) contributes at least one counted factor at \(C_{i+1}\).
Exactness gives monotonicity with multiplicities, even if some of the resulting classes coincide.
If a simple \(R\) at \(C_j\) contributes, its induction and that of \(j'P_j\) share \(j'P_i\) for some \(j'\in J_*\).
Restriction of the common constituent identifies \(R\) with a transport of \(j'P_j\) by a lift over \(C_i\).
Thus \(u_i(R)=u_i(P_j)\le u_i(P_0)\), using the occurrence of \(P_j\) on induction from \(P_0\).
For (6) the same test at \(C_0\) corrects any contributing \(j'\) by a lift \(h\) with \(hj'P_0=P_0\).
Transport by \(h\) is inner upstairs, so it leaves the class of \(j'P_i\) unchanged.
Conversely the stabilizer transports the whole induction to itself.
All the classes it reaches have the common multiplicity \(e_i\) by finite cyclic character twisting.

For the restricted use of C626, \(\pi(M)\le H_{*,0}\) and \(J_*\) normalizes \(H_*\) and fixes the rational degrees.
The stable factors of C568 are unchanged, with the orbit partition now taken under \(H_{*,0}\).
First coefficients multiply up to an action by \(\pi(M)\) and a monomial, and conjugation preserves the inherited order there.
Changes of a generator lift use \(M\), while conjugation by the lift itself acts through \(H_{*,0}\).
This verifies the basis and lift invariance needed in C626 without convexity of \(H_{*,0}\).
On the zero set of the orbit count, pairing numerator and denominator occurrences within each orbit gives invariance of the scalar under \(J_*\) by normalization of \(H_*\).

Write \(n=[C_i:\mathbb Z]\), \(k=\dim_{D'}P_0\), \(k'=\dim_{D'}P_i\) and \(r'\) for the total number of constituent classes.
In the cyclic block shift only the return to the first block introduces the original action matrix.
Taking the factor count and comparing dimensions gives \(d_{C_0}(P_0)=r'e_i d_{C_i}(P_i)\) and \(r'e_i k'=nk\).
The absolute value of a nonzero coordinate bounds \(r'e_i\), hence (6), without a period assumption.
Otherwise \(d_{C_i}\) vanishes on all constituents and the stabilizer orbit lies in a single scalar fiber.
The group \(C_i\) contains \(1/n\), so (3) bounds the order of \(\mu_n\cap\Theta\) for the restricted period group of C626 by one constant \(M_0\), taking the least common multiple of the integers through the bound.
Twisting by \(\zeta\in\mu_n\) changes the scalar by \(\zeta^{2k'}\) modulo \(\Theta\).
Dividing the preimage bound \(2k'M_0\) by the twist stabilizer size \(n/r'\) gives at most \(2kM_0/e_i\) classes in the fiber.
This bounds (6) itself, also for repeated stages.
Only the periods of \(H_{*,0}\) entered this estimate.

Each fixed finite length input now has nondecreasing integer counts bounded by its length times the bound on (6).
This applies to the image of \(P\), so the eventual normalization constant \(b\) is a positive integer.
Every fraction in \(F_{A_*}\) has numerator and denominator at a common stage, proving (7) with the same \(b\) throughout that division ring.

### Localization and the two limits

Taking eventual values preserves additivity and nonnegativity on modules.
For a nonzero numerator \(a\) and a denominator \(d\) of value zero in a common stage \(T\), write \(aT\cap dT=arT\).
Left multiplication by \(a\) injects \(T/rT\) into \(T/dT\), giving \(v_*(r)=0\).
This supplies right denominators and common multiples of denominators.
Removing unit denominators leaves finitely many right ideal generators in one principal stage, and the fractions give \(F_{A_*}\).
Clearing columns and triangularizing at a common stage gives nonnegative diagonal values, whose sum vanishes only when every diagonal is a unit after localization.
Applying the same inequality to an inverse gives the converse.
These are the hypotheses for the discrete calculation in C624, where a strict enlargement of the module of constant columns strictly decreases a nonnegative minor value in \(b^{-1}\mathbb Z\).

For (8) fix \(x\) and a single stage \(T_{C_j}\) of definition.
If \(xd=a\) with \(v_i(d)=0\), decompose \(d\) into coset components \(d_h h\) over that stage.
Multiplication by \(x\) preserves the cosets, so comparison with the components of \(a\) gives \(xd_h\in T_{C_j}\).
The same generator \(z\) of the right ideal in (8) divides every \(d_h\) on the left, hence divides \(d\).
Polynomial nonnegativity gives \(v_i(z)=0\) even when \(C_i\) is outside the chosen stage.
Thus \(v_*(z)=0\), which suffices for (8) despite the possible dependence of \(d\) on \(i\).

The coefficients of all \(D_m\) and their \(J_*\)-translates generate a countable division subring after including \(H\).
The pointwise bounds allow both diagonal subsequences there.
For each fixed full matrix the first coefficients of finitely many fixed pivots suffice for both limits.
In particular (5) persists for all \(m\), and the intersection defining \(S_0\) before extraction retains all these entries coefficientwise and contains \(H\) in its units.

For a matrix over \(R_\Pi\) its full supports lie in \(W\cap U\).
The finite alphabet argument on \(B/W\) bounds the strict itineraries, and stationary steps at their finitely many visited cosets also give only finitely many factors in \(W\).
Thus the supports lie in \(\Delta_l\cap U\) for all sufficiently large \(l\) depending on the matrix.
The new lifts have factors over \(\Delta_l\cap H_0\) and act on \(S_*,v_*\) as required.
Removing those lifts puts the inner supports over \(A_*\).
Translating a finite denominator to have a degree zero term and retaining its \(A_*\)-part proves membership in \(F_{A_*}\) in the original order.
The lift changes are units in every \(S_{l,i}\), so (8) gives membership in \(S_*\).
Elimination over the two division subrings inside the common series ring uses the same pivots, whose first coefficients in these coordinates lie in \(F_0\cap F_{A_*}\).
There \(v_l=v_*\) by eventual constancy.
Hence the discrete comparison gives nonnegativity for \(v_l\), then for \(v\) at \(\Pi\).

At successors in C625 the inner ring and value are invariant and the matrix inequality forces zero on units by inversion.
Restriction to a coset and translation preserve the support bound, and nested convex cosets and jumps lift through the ordered quotient.
At an unattained limit each entry support lies in a proper convex subgroup by the support calculation used there, so a single earlier stage contains the finite matrix.
This gives the inequality at \(\Gamma\), also for a tower of length zero.
Equation (5) for arbitrarily large \(m\) forces \(w_Q-w_P\ge0\).

### Regular trace and scope

The indicator and denominator \(J_*\) count each signed multiplicity in the transported orbit once.
The logarithmic weight is constant on that orbit and induction preserves its total.
Summing over the finitely many contributing ratios and jump orbits telescopes the normalized pivot restrictions from \(K\) to \(G\).
On restricting the group, power bounds identify the jumps by intersection and fixing a nonzero restricted jump degree forces the ambient dilation to equal one.
The tower restricts by intersection, the characters restrict to a separating family and the tested periods can only decrease in number.
The version for individual stabilizers assumes the choices directly in the countable comparisons.

The equivariant quotients must satisfy the hypotheses for their actual actions.
The specialization in C568 preserves the finitely many required leading numerators and denominators eventually.
The fixed term count and height give uniform logarithmic tails on the kernel, while regularization on bounded Gram spectra gives upper semicontinuity of the ordinary logarithm on the group.
Clearing denominators changes both sides by the same amount since \(x\mapsto\ell_K(c(x))\) is a homomorphism to \((\mathbb R,+)\).
At equal positive ranks the full minor comparison and C567 (5) give the second chain for every indicated minor.
Rank zero contributes zero, and restriction to a subgroup of finite index multiplies the summed spectral trace by the index, preserving the asserted nonnegativity.

### The example

The two shifts preserve the pairing respectively up to factors one and three, exactly matching their central actions.
The commutator of \(x_{i,k}\) and \(y_j\) is \(z_{3^k2^{i-j}}\), generating the specified central copy of \(D_*\) as the indices vary.
The successive comparisons are invariant under conjugation by the shifts and the remaining group elements.
The first nonzero vector or Magnus coefficient is additive at its position on the subgroup vanishing at all earlier positions.
Powers compare positive elements with the same first position, giving cyclic jumps there.
At the bottom the dilation is \(3^{\operatorname{exp}_s}\), giving precisely the convex kernel \(J_0=W\).

The period of \(bC\) under \(h\in D_*\) is the order of \(b^{-1}hb\) modulo \(C\), a power of three.
Finite vector supports give the same conclusion for their periods.
In a finitely generated subgroup of \(W\), shifts by \(t\) preserve the lower bound on the \(k\)-indices.
Products and inverses add central terms in a single \(3^{-b}\mathbb Z[1/2]\) after also bounding the generators' central denominators.
This proves (1), while every nonzero rational direction on \(D_*\) has denominators divisible by arbitrarily large powers of three.
The periods \(3^i\) of \(e_C\) thus violate C626 (1).
In a quotient satisfying that condition the periods of the images must all divide one \(3^b\), so \(i=b+1\) forces the stated identification under \(z_{1/3}\).

For a cyclically reduced nonempty word \(w\), the two forbidden initial letters for \(h\) exclude cancellation against either sign of a power of \(w\).
Both \(h\) and \(h^{-1}\) begin in \(a\) and end in \(a^{-1}\), proving freeness of the indicated pair by reduction.
In a smallest convex subgroup containing a free pair the upper subgroup of the larger of the two jumps must equal that convex subgroup.
The lower jump subgroup then meets the free subgroup in a nontrivial normal subgroup by the commutator, contradicting minimality.
Exclusion of a free pair passes to quotients by lifting, to extensions by this normal subgroup argument, to finite index overgroups by taking powers, and to subgroups and directed unions directly.
This excludes \(F_2\) throughout \(\mathcal C\), hence excludes C627 (4) since \(F_2\) survives modulo every allowed lower subgroup.

In C625 a nontrivial projection of the starting convex subgroup to \(F_2\) forces inclusion of the entire lower factor, where \(x_{0,0},y_0,t\) already give a dyadic central subgroup killed by every integer character.
Otherwise intersecting the tower with \(F_2\) would build that free group from groups excluding a free pair.
Finally the width-one polynomial \(1-2z_1\) gives a one-dimensional simple with initial term one and logarithm \(\log 2\) by the cyclic Haar calculation.
The copy of \(J_0\) fixes the polynomial and preserves the coefficient field also on the indicated quotients.
Thus the same distinctions hold for this individual stabilizer in the prescribed order.

### Sources and limits

I checked the cited project arguments at their uses and compared them with the supporting findings below.
For C549, C572, C623 v2 and C624–C627 I recovered the reviewed candidate hashes by removing the later decision selections in memory.
For C567 and C568 I checked the current multiplication formula, orbit indexing and homomorphism in the denominator calculation against R512 and R513.
I used the recorded source inspections below, including the [JZLA20 clarifications](../literature/JZLA20/Yin_U001.md#source-corrections).
For attribution of the finite alphabet and Magnus arguments I used [R464](Yin_R_A0464_v1.md#sources-and-limits) and [C376](../../claims/Yin_C_A0376_v1.md#a-nonzero-alternating-coefficient).
The argument about a free pair in a normal subgroup uses direct reduction of words.
I found no unresolved source or attribution issue for these uses.
I did not re-audit the original external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0628_v1.md#decision-initial) | The open decision of 2026-12-14T16:42 UTC at the recorded blob and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0628_v1.md#statement) | Local condition (1), both bounds (2), mixed alternatives, tower, individual stabilizers, subgroups, equivariant quotients, rank zero and finite extensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0628_v1.md#argument) | Whole proof including (3)–(8), the single constituent condition, localization, both limits, the example and the exclusion of a free pair. |
| [Finding](#finding) | [C624](../../claims/Yin_C_A0624_v1.md#one-coefficient-stage) | Denominator restriction, discrete comparison, fixed list, power identity, full supports, finite itineraries, signed sum and Magnus order, with [R575](Yin_R_A0575_v1.md#finding). |
| [Finding](#finding) | [C572](../../claims/Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Restriction, detection in (6), finite lattice localization and matrix criterion (9), with [R517](Yin_R_A0517_v1.md#finding). |
| [Finding](#finding) | [C549](../../claims/Yin_C_A0549_v1.md#cyclic-stages-and-induction) | Coset basis, induction, twisting, common constituent test and cokernel calculation, with [R492](Yin_R_A0492_v1.md#finding). |
| [Finding](#finding) | [C626](../../claims/Yin_C_A0626_v1.md#induction-and-twisting) | Period and denominator bounds, stable factors, (7)–(8) on the restricted subgroup and passage to the integral estimates, with [R577](Yin_R_A0577_v1.md#finding). |
| [Finding](#finding) | [C625](../../claims/Yin_C_A0625_v1.md#a-convergent-sequence-of-weights) | Uniform bound, subrings, tower, inherited orders, bilinear pairing and logarithmic comparison, with [R576](Yin_R_A0576_v1.md#finding). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) | Finite lattices, telescoping, jump restriction, equivariant approximation, full minors and finite extensions, with [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#statement) | Crossed series, regular rank, presentations and prime losses, with [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C627](../../claims/Yin_C_A0627_v1.md#statement) | The class and jump alternative (4), including the countable option, with [R578](Yin_R_A0578_v1.md#finding). |
| [Finding](#finding) | [C623 v2](../../claims/Yin_C_A0623_v2.md#an-example-with-an-infinite-decreasing-chain-in-every-order) | Scalar skew Laurent module, logarithm and stabilizer, with [R573](Yin_R_A0573_v1.md#finding). |
| [Finding](#finding) | [Coh06](Yin_R_A0570_v1.md#the-determinant-and-the-choice-of-comparison) | Cambridge 2006, §7.10, p. 494 and pp. xvi–xvii for the determinant over division rings. |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Coh06b, Theorem 4.1 on bi-ordered groups and the support rules used for the crossed products in C567. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | arXiv v4, Theorem 5.2 and [Corollary 6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof) for Hughes-free uniqueness and the analytic division closure on locally indicable groups. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5–2.6 on affiliated logarithms and products, with the matrix trace rescaled to its sum. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar logarithms on the free abelian support groups, including the cyclic example. |
| [Finding](#finding) | [Dob17](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Theorem 1.1, p. 484 for the fixed term count and height in the kernel approximation. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Omitted-zero normalization and Theorem 14.18 on finite index. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of this result for the full questions. |
