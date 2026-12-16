---
author: Yin
---

# Independent review of Kazhdan groups in column approximations

## Finding

At 2026-12-15T23:50 UTC I found the full [statement of C708 v1](../../claims/Yin_C_A0708_v1.md#statement) proved at Git blob `2cfa40ca257add8be263765ac55e6f18ca9bcdf9`.
I reviewed for Yin in a separate isolated agent context and took no part in development or repair.
I received the fixed input, scope and reference to [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) without development dialogue, author defenses or a proposed verdict.
I formed and reported my initial findings from the mathematics and sources before comparing the independent findings on the upstream inputs.
The result excludes the specified general approximations of the block group.
It leaves its determinant bound undecided and does not assess Task completion.

### Components and the limiting representation

Column equality is preserved under left multiplication by injectivity on pairs and transported under right multiplication by a permutation of the sites.
Thus a fixed word has error bounded by the sum of the errors at its letters, including inverses.
In (1) every agreeing outer column gives an entire agreeing fiber.
A nonzero ultralimit at a word gives a single positive lower bound compatible with each finite list of relations, so repeated choices of an index and changes of marking cause no problem.

After diagonal extraction the kernel of the permutation image consists exactly of words with vanishing moved fraction.
The Cartesian powers of C658 amplify every fixed finite list of positive limiting moved fractions before one chooses an index.
This gives soficity of the image, and pullback along the quotient preserves the invariant subspace for the Kazhdan estimate.
In the product with a sofic model of the image, the error of each relation is bounded by the sum of its two errors, and every original differing column still differs throughout its fiber.
For the chosen distinct nontrivial image letters this is precisely the free group input of [Alekseev and Thom, arXiv:2608.05362v1, pp. 3–4](../../literature/pdf/AT26.pdf#page=3).
I accept Theorem 2.5 at statement level with the outgoing boundary of Definition 2.2.
The edited letters preserve each component, and copying them to duplicate letters can only increase the left side of (3).
For a finite image, the complete table at a good site identifies every translate with the corresponding translated table, so the good sites form regular orbits for the representatives.
The original letters agree asymptotically with their representatives, even for the trivial image.
Single points satisfy (3) for every positive constant.

If the mean sum of relation errors is \(u>0\), components exceeding \(\sqrt u\) have weight at most \(\sqrt u\).
For \(u=0\) no component has positive error.
Since length is bounded by one, the surviving word keeps at least half the prescribed lower bound on some retained component.
On it the sum of outgoing boundaries of all but a largest color controls their total mass.
Integrating the same inequality over sublevel sets of mass at most half gives the claimed real function estimate.

If (4) fails then on a subsequence the infimum of the unscaled error stays bounded away from zero, since otherwise approximate minimizers give (4).
The derivative in \(\log t\) is bounded in absolute value by \(\sup_{u\ge0}u e^{-u}=1/e\) per term, uniformly over fields.
The integer distance lower bound and a fixed trial field at large scale therefore bracket \(a\) for each index.
The argument requires no attainment of the infimum.

Each edge in the symmetric difference of the root paths contributes one factor \(e^{-1/t_n}\) to the tensor inner product in (5).
Every finite Gram matrix is positive semidefinite, independently of valence.
For two words equal in \(\Gamma\), the common input columns give equally many common output sites and the squared difference elsewhere is at most four.
This identification applies also after right multiplication of both words by any index of an orbit vector.
Hence each relation fixes the entire limiting span.
Only here is the [Kazhdan estimate of Burton and Juschenko, arXiv:2612.02968v1, p. 2](../../literature/pdf/BJ26.pdf#page=2) needed, with the finite word length factor for the chosen marking.
The closed convex hull of the orbit has a unique minimum norm vector by the midpoint identity, and invariance makes it the projection of \(f\) onto the invariant space.
Finite convex approximants consequently give (7) by Gram convergence for the combinations and their generator translates, followed by diagonal selection.
The pointwise norm bound survives because all coefficients in these combinations are nonnegative and sum to one.

### Recovering a vertex

The exceptional fraction in the majority test is at most \(0.16\).
Taking the supremum changes each coefficient error by at most the same edge error, since the tree action permutes all vertices.
Expansion therefore yields \(b\ge0.9\) on a fraction tending to one.
No supremum needs to be attained for the levels used.
The bound \(\|k_v+k_w\|\ge2r\) gives \(e^{-d(v,w)/t_n}\ge0.28\) even at \(r=0.8\).

For a diameter pair, projecting a point to the joining path gives exactly the midpoint formula, also for a singleton.
Applying it at the center of the larger of two nested sets bounds the center displacement by half their diameter difference.
The centers are measurable in the level because each diameter is integer valued, bounded and monotone, with unchanged center whenever it stays constant.
For \(\delta\le0.01\) the two sets being compared lie between the same inner and outer level sets at the destination.
The mean diameter difference is bounded by \(2\delta\cdot 2t_n/0.05=80\delta t_n\).
No edge stabilizer exchanges its endpoints, so rounding is equivariant even when the centers coincide.
Otherwise their distance is at least \(1/2\), and rounding adds at most one.
The mean scaled cost is thus at most \(240\delta\) on those edges.
The remaining edges have vanishing total proportion by (7) and the good site estimate.
Averaging a common threshold gives \(m_n(t_n)=o(1)\), contradicting its fixed positive value without any uniform displacement hypothesis.

Orbit coloring and the displayed change of basis put almost every generator entry in the chosen stabilizer.
The exceptions can be erased before each fixed word test.
For a sofic stabilizer, impose the multiplication tests for the finite lists of prefixes, inverses and entries after the outer set has been chosen.
Moved sites cost one, and on fixed sites the resulting moved fractions converge to the indicators of nonidentity labels with arbitrarily small error on the whole finite list.
This supplies the required lengths even for relations with small nonzero error.
Finite products of the resulting detecting images give simultaneous separation on each finite list, hence soficity of the stated subgroups.

### The normal subgroup and coefficient operations

After selection the permutations still induce homomorphisms along every free ultrafilter on every subsequence.
The common kernel assumption thus forces ordinary convergence to zero of the permutation lengths of all the \(w_i\).
At their common fixed sites the finite presentation tests give genuine images of \(A\) except on a set of vanishing mass.
A fixed expression for \(w\) in these generators forces nontrivial images on positive mass.
The two conjugation lists give both inclusions in (8) at opposite ends of each good edge.
Expansion makes a single nontrivial conjugacy class predominant.
The change of basis and replacement of exceptional labels preserve the simultaneous fixed site and generation tests off a vanishing fraction because the list is finite.

At an inner column, the elements fixing that column with identity label form a subgroup.
Thus (9) forces at least one of the generators to differ there, even when no individual generator works at all columns.
The sum of their lengths is at least \(1-o(1)\), so a fixed generator survives on a subsequence, contradicting membership in the common kernel by the vertex argument.
A trivial \(N\) permits no surviving word to begin with.

Restriction and projection preserve the normalizer inclusion whenever the projected image of \(J\) is nontrivial.
A kernel admitting only trivial maps from \(A\) cannot contain \(J\).
For a finite index subgroup either the coset image detects \(J\), or \(J\) fixes every normalizer coset and conjugation by each representative carries \(J\) onto itself.
The section labels multiply by cancellation, with no normality requirement on the finite index subgroup.
In a restricted wreath product, if \(J\) lies in the base, the union of the supports of its generators equals the union of the supports of all its elements and is finite.
The projected normalizer permutes this union since the coordinate changes are conjugations.
The destination labels multiply in the prescribed order, and transport on one orbit conjugates all the evaluation images to the same nontrivial group.
Each column still sees its entire image, giving a constant nontrivial label in the order two case before the next substitution.
All these operations precede the approximation step.
A finite table containing the identity, inverses and successive products preserves every required equality and inequation exactly, so the final local embedding step requires no depth bound.

### Block group and source coverage

[De Cornulier, corrected manuscript, Definition 2.4 and Proposition 2.7, pp. 3–4](../../literature/pdf/Cor07--corrected-2010.pdf#page=3) give finite generation and property (T) for precisely the quotient by the integral corner with \(p=2\) and sizes \(1,3,3,1\).
I accept this statement and use [R610](Yin_R_A0610_v1.md#finding) for the nonsoficity input and the corrected finite presentation argument of C659.
Detection of \(j\) would give injectivity on the dyadic line modulo integers, since every nonzero subgroup contains \(j\).
Together with the residually finite quotient by that line this would give a sofic embedding.
For any fixed finite presentation, each kernel word uses finitely many conjugates of relators or their inverses, giving the asserted uniform implication by contradiction for every positive tolerance.

In C696 and C697 all loop maps preserve the central line pointwise, so the two indicated quotients retain injective edge maps.
The fundamental group acts on the coset tree in [Diekert and Weiß, arXiv:1307.8297v3, §3.3, p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) by left translation without inversions, with stabilizers conjugate to the vertex group.
By [R647](Yin_R_A0647_v1.md#finding) and [R648](Yin_R_A0648_v1.md#finding) the vertex after deletion of the last star coordinate is residually finite at every unflagged index.
Projection onto the star commutes with the remaining actions and is injective on the deleted line modulo \(2\mathbb Z\).
The two projections are therefore jointly injective.
For the second target, scaling both off-center coordinates by \(2^m\) scales their pairing by \(2^{2m}\), leaving the last coordinate modulo \(2^{2m+1}\) well defined under reduction by any multiple.
The integral column version is a subgroup of this model.
For the cyclic action \(\alpha\) the shift argument of C555 uses the translates \(\alpha^{-i}(g)\) on an interval, with only a boundary of relative size tending to zero for each fixed shift.
Neither this argument nor the finite extension argument of C555 uses torsion-freeness.
I checked the calculation in C707 directly without assuming its other conclusions.
The free finite residual of \(H\) in [R651](Yin_R_A0651_v1.md#finding) contains no involution and the groups \(K,W(K),B\) there are torsion-free.
This covers precisely the starting groups needed for the mixed products and cyclic lamps of C700, also with a sofic direct factor.

I checked [Jaikin-Zapirain, §6.3, pp. 493–494](../../literature/pdf/JZ19.pdf#page=30) against [R400](Yin_R_A0400_v1.md#general-approximation).
Free left action and commuting right action give \(h^{-1}r_x\mapsto(ah)^{-1}r_y\) under inverse right translation, so fixation is exactly the identity column test.
The finite ball tests imply length tending to one at \(j\).
No determinant or rank convergence result is a premise here.
The vertex argument controls only the generators of the Kazhdan source, so it supplies no common stabilizer for the additional free generators of [C467](../../claims/Yin_C_A0467_v1.md#statement).

For attribution, the tree distance in [Bekka, de la Harpe and Valette, draft of 23 February 2007, pp. 89–90](../../literature/pdf/BHV08--draft-2007.pdf#page=95) is conditionally of negative type by [Example C.2.2(iii), pp. 367–368](../../literature/pdf/BHV08--draft-2007.pdf#page=373).
[Schoenberg's theorem C.3.2, pp. 371–372](../../literature/pdf/BHV08--draft-2007.pdf#page=377) with parameter \(1/t_n\) gives the kernel of (5) on the discrete vertex set.
Both span constructions are instances of [the GNS construction, Theorem C.1.4, pp. 362–363](../../literature/pdf/BHV08--draft-2007.pdf#page=368).
The invariant minimum norm argument also occurs in the [proof of Proposition 1.1.5, p. 34](../../literature/pdf/BHV08--draft-2007.pdf#page=40).
These comparisons identify steps proved locally.

I verified the reviewed candidate hashes of C553, C586, C658, C659, C696, C697 and C700 by restoring their initial selections in memory and omitting the later decisions.
For C700 this also required recombining the four pairs of split dependency rows identified in its later decision.
Both extension passages in C555 agree with the reviewed blob in [R499](Yin_R_A0499_v1.md#finding).
I found no unresolved source issue at the uses above.
I did not re-audit the underlying external theorems, repeat the exploratory search or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0708_v1.md#decision-initial) | Initial decision of 2026-12-15T23:31 UTC with the selected inputs at the inspected blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0708_v1.md#statement) | All quantifiers, (1)–(2), vertex reduction, soficity, common kernel, coefficient families and block group. |
| [Finding](#finding) | [Components](../../claims/Yin_C_A0708_v1.md#retaining-an-expanding-component) | Markings, amplification, edits, selection and both consequences of (3). |
| [Finding](#finding) | [Vertex field](../../claims/Yin_C_A0708_v1.md#a-field-of-vertices) | Whole proof of (4), scale choice, (5)–(7), center estimates and equivariant rounding. |
| [Finding](#finding) | [Stabilizer](../../claims/Yin_C_A0708_v1.md#passing-to-coefficients-in-one-stabilizer) | Orbit reduction, change of basis, column lengths and simultaneous sofic tests. |
| [Finding](#finding) | [Normalizer](../../claims/Yin_C_A0708_v1.md#reduction-for-a-normal-subgroup) | Both inclusions in (8), every column in (9), all operations and finite table transfer. |
| [Finding](#finding) | [Block group](../../claims/Yin_C_A0708_v1.md#application-to-the-dyadic-block-group) | Both coloring families, residuals, general approximations and uniform exclusion. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0708_v1.md#sources-and-scope) | Source uses and limits, including the absence of a general transfer to normalizers. |
| [Finding](#finding) | [Alekseev and Thom](../../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 and the free group and boundary conventions on p. 3. |
| [Finding](#finding) | [C658](../../claims/Yin_C_A0658_v1.md#sofic-images-and-the-common-involution) | Arbitrary permutation ultraproducts by Cartesian powers as in [R609](Yin_R_A0609_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Finite extension and [shift](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) arguments as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [De Cornulier](../../literature/pdf/Cor07--corrected-2010.pdf#page=4) | Corrected manuscript, Definition 2.4 and Proposition 2.7 for the exact central quotient. |
| [Finding](#finding) | [C659](../../claims/Yin_C_A0659_v1.md#a-finitely-presented-hyperlinear-example) | Involution in the common kernel and [finite presentability](../../claims/Yin_C_A0659_v1.md#the-finite-presentation-input-and-a-correction-in-degree-two) as in R610. |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Tree action as in [R532](Yin_R_A0532_v1.md#finding), with the coset description checked in Diekert and Weiß. |
| [Finding](#finding) | [C696](../../claims/Yin_C_A0696_v1.md#two-residually-finite-groups) | Vertex and quotient in (5), using R647 for separation. |
| [Finding](#finding) | [C697](../../claims/Yin_C_A0697_v1.md#compatibility-on-every-loop) | Star projection, scaling and quotient in (6), using R648 for separation. |
| [Finding](#finding) | [C700](../../claims/Yin_C_A0700_v1.md#the-finite-residual) | Torsion, free residual and the [mixed tests](../../claims/Yin_C_A0700_v1.md#the-diagonal-choice) as in R651. |
| [Finding](#finding) | [C707](../../claims/Yin_C_A0707_v1.md#the-vertices-are-always-sofic) | Direct comparison of the two projections and star calculation only. |
| [Finding](#finding) | [C553](../../claims/Yin_C_A0553_v1.md#the-action-on-components) | Largest class estimate as in [R496](Yin_R_A0496_v1.md#finding). |
| [Finding](#finding) | [Burton and Juschenko](../../literature/pdf/BJ26.pdf#page=2) | Kazhdan pair convention, block group and Theorem A. |
| [Finding](#finding) | [Bekka, de la Harpe and Valette](../../literature/pdf/BHV08--draft-2007.pdf#page=96) | Tree distance, kernel, GNS and orbit hull attributions above. |
| [Finding](#finding) | [Jaikin-Zapirain](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Free left action and local word tests in [C458](../../claims/Yin_C_A0458_v1.md#general-approximations). |
