---
author: Yin
---

# Independent review of cyclic coefficient stages and a tower of ordered quotients

## Finding

At 2026-12-14T16:08 UTC I independently reviewed for Yin the entire [C625 v1 candidate](../../claims/Yin_C_A0625_v1.md#decision-initial) of 2026-12-14T16:05 UTC.
The unfiltered Git blob was `42992a34856c96d9532e62239a3e76e0d076347c`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and review scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the supporting project reviews and a format example.

The proof establishes (3) with the additional jump alternative (1)–(2), including its use on the individual stabilizers in the specified countable comparisons.
I found no mathematical gap.
This result concerns the stated extensions and leaves the general lower bounds of A0006 open.

### The fixed matrices and the limit

The count in C572 (5) commutes with induction because the number of transported summands on restriction cancels the index in the denominator.
For \(j\in J_*\) the transport fixes the degrees in \(L'\) and takes \(P\) to its \(H\)-orbit.
Thus each translated count in C624 still detects only \(H\)-translates of constituents of \(\operatorname{Ind}_L^{L'}P\) by C572 (6).
The sum over distinct translates is finite by C572 (7).
After normalization the total on that induction is one, with nonnegative terms including multiplicities.
Each constituent therefore has value at most one, as does each of its \(H\)-translates by invariance.
This gives the absolute multiplicity bound for any fixed signed divisor, without requiring the same lattice for all \(x\).

On the finite list in C624 the only contributing dilation for a given positive ratio \(a\) is \(a/a_*\).
The common lattice contains all the corresponding transported degrees and the normalized count there is the indicator of \(H\cdot P\).
Consequently both the exceptional orbits and the values of their site blocks are fixed.
Replacing the exceptional Schur block by the identity uses the same complementary inverse in the ambient space for every direction.
Eliminating the exceptional orbits preserves the other site diagonals because the corrections strictly advance sites.
This computes both comparison costs before any matrix inequality over the right series ring.
In C620 (8) the denominator \(I+ZP_0^{-1}U\) has value \(w_P\) by interchanging the finite-rank factors.
It occurs once in the factorization of \(TJ_0^{-1}-I\) there, and the two finite-rank shears give \(\delta(TJ_0^{-1})=w_Q-w_P\).
The equality in C620 (7) uses only forward powers in the numerator and gives the full \(D_m\) of (4) with exactly this sign and one denominator cost.
The compressed geometric inverses restrict intermediate sites and use only positive letters in the original group.
Together with the fixed translations and projections this gives (5) independently of the choice of direction and before imposing a hypothesis on a convex hull.

For (7), write \(A_i=\chi_0(\Delta_i\cap H_0)\) and \(V_i=\mathbb Q A_i\cap\mathbb Q L\), which is finite dimensional.
Every nonzero vector in \(V_i\) has a nonzero integral multiple in \(A_i\), so (1) makes the rational extensions of the characters on \(A_i\) span the dual of \(V_i\) upon restriction.
A finite rational combination matching \(\psi\) there has bounded denominators on all of \(A_i\), also allowing the zero image.
It extends together with \(\psi\) to the desired rational direction.

There are countably many coefficients since the matrices are finite, the powers countable and their degrees in the countable \(\Gamma\).
Adjoining the translates and closing under division ring operations preserves countability and gives an invariant \(F_0\) containing all section factors.
Successive subsequences and the diagonal give pointwise convergence on \(F_0^\times\).
The product and conjugation identities pass to the limit at each fixed pair of arguments.
The first coefficient of a product uses only these identities and a factor in \(H\) of value zero.
A fixed Gaussian elimination over \(\mathcal E_Y\) uses finitely many first coefficients in \(F_0^\times\), proving (8) even though the set of matrices can be uncountable.
Elimination detects the same fullness over a division subring of definition and over the larger division ring.
This applies in particular to all \(D_m\).

### The starting subgroup

The expansion on \(B\) respects products by convexity of the sites and finite convolution at each degree.
The product of two support bounds uses
\[
                 P^* b Q^* c\ \subseteq\ (P\cup bQb^{-1})^*bc .
\]
Conjugation preserves positivity of the letters.
All lift changes within a degree use units in \(H\), so the coefficient condition in \(S_0\) and the full support condition together give the claimed subrings and normalizer actions.

At \(\Pi\) all occupied degrees in \(B\) belong to \(W\cap U\) since \(H_0\le W\cap U\).
On \(B/W\) a proper subsequence comparison between strict itineraries with the same endpoints is impossible by strict increase at the extra step and order preservation thereafter.
The finite alphabet lemma gives finitely many such itineraries.
The stationary letters too yield only finitely many factors \(s_{C'}^{-1}a s_C\) for the visited cosets, and these telescope with the initial factor \(s_{bW}^{-1}b\).
Thus one finitely generated subgroup of \(W\) contains the full supports of this matrix, even if they are infinite and \(W\) is not normal.
All sufficiently late \(\Delta_i\) on the diagonal subsequence contain that subgroup.

For such \(i\) the new lifts have degrees in \(\Delta_i\cap U\).
Both their factors and the remaining degrees of each coefficient after removing its lift lie over \(\Delta_i\cap H_0\).
The cyclic stage \(C\) generated by the image in (7) and \(\mathbb Z\) therefore contains all their rational degrees.
C624 (3) puts the coefficients in \(F_C\cap S_i\), and the factors are units already in \(T_C\).
Conjugation by the lifts fixes \(\Lambda\) and preserves the stage rings and \(v_i\).
The discrete calculation of C624 applies because at this stage the normalized finite rational sum has discrete values, finitely generated right ideals are principal and a full matrix of value zero has its inverse in the stage ring.
Elimination inside the stage series division ring gives the original first value since changes of lifts cost zero.
This proves eventual nonnegativity for each fixed matrix.
Equation (8) then gives (9) with one common weight, without any discreteness assertion for the limit or a uniform starting index over the matrices.

### Successors and limits

Each occupied site contains a degree with nonzero coefficient in the expansion and the sites are disjoint.
For (5) the initial site is \(bH_0\) and the terminal site is \(H_0\gamma\).
Right translation by \(U/H_0\) is well defined by normalization and preserves order by bi-invariance.
At each site this orbit map is strictly increasing, and positive left letters act by weak advances commuting with it.
Hence C622 supplies all three support conclusions on \(\Gamma\).

With \(Y\) normal and convex in its successor \(Z\), grouping by \(Z/Y\) gives the same series multiplication and the same first value by taking the least occupied coset and then its least term.
Removing the representative of a coset cuts and translates the full support, preserving (5) and giving coefficients in \(R_Y\).
Conjugation preserves this ring and the value, and the new factors are lifts with degrees in \(Y\), hence units there.
Applying (9) to a unit and its inverse gives zero on every unit of \(R_Y\).
In particular the unit condition used in the descent of C623 v2 is satisfied.

For the quotient map \(q:Z\to Z/Y\), an entry support \(A\subseteq Z\) has outer support \(q(A)\).
For any convex coset \(C\) in the quotient one has \(q(A)\cap C=q(A\cap q^{-1}C)\).
The preimages are convex cosets in \(\Gamma\) since \(Z\) is convex there.
Nested intersections thus stabilize by C622.
An intermediate convex subgroup in a lifted jump would contain \(Y\) and project to an intermediate subgroup downstairs, so jumps lift as well.
The two real jump quotients agree as ordered groups, and a real upper bound can be increased to a group element before pulling it back.
This transfers finiteness below.
The matrix implication of C623 v2 now gives (9) at \(Z\) with no extra inverse support hypothesis.

At a limit with no earlier attainment, C622 puts each entry support in a proper convex subgroup of the union.
An earlier stage containing an element outside that subgroup contains the subgroup by comparability.
The largest of finitely many such indices suffices for the whole matrix and elimination preserves its value.
Repeated stages and a tower of length zero need no extra step.

### The regular logarithm and the example

All \(D_m\) belong to the ring at the last stage, so (4) and (9) force \(w_Q-w_P\ge0\) by letting \(m\) increase.
The stabilizer denominator \(J_*\) and value one on \(P\) count each signed multiplicity on the transported orbit once.
The logarithmic weight is constant on that orbit and induction preserves its total.
Zero ratios contribute zero, and summing the jump differences of the normalized pivots telescopes over their finitely many positive letters.

Power bounds identify the restricted jump by intersection.
Fixing a nonzero element of its quotient forces the ambient dilation to equal one.
Since \(H_0\le W\), the starting group after restriction is exactly the intersection with \(\Pi\), and the characters in (1) restrict to separating characters.
Intersecting the tower preserves normality at each successor, the ordered embeddings of its new factors in the old ones and the unions at limits.
The individual stabilizer version assumes the required conditions directly in each countable comparison.
For equivariant approximation C568 preserves the finitely many leading numerators and denominators eventually.
Its uniform logarithmic tail gives convergence on the kernel, and regularization of the bounded Gram spectra gives upper semicontinuity on the ambient group.
Clearing coefficients adds the same logarithm on both sides.
The full minor comparison at equal positive ranks and C567 (5) give the second chain of (3) for every indicated minor.
Rank zero contributes zero, and restriction to a subgroup of finite index multiplies the summed trace by that index, preserving nonnegativity.

The bilinear cross term gives the commutator \(z_{2^{i-j}}\), unchanged under simultaneous shift.
The shifted basis elements and these commutators generate the first factor.
The shift increases the first differing index by one without changing the order of the two vector entries there, and ambient conjugation preserves the order on the kernel \(F_2\times D_*\).
The coefficient at the first differing vector or Magnus position is additive on its corresponding jump and takes integer values, as does the exponent of \(t\).
The central dyadics form the bottom jump.
Projection from \(W\) bounds the denominators of each finitely generated subgroup there, while \(\Delta=B\) contains every dyadic and the latter have no nonzero integer character.
Both steps displayed above \(F_2\) are convex and normal with abelian quotients.
The commutators in the free factor yield decreasing jumps, and the vector tails give strictly decreasing convex subgroups of the finitely generated \(\Gamma/F_2\).
This last comparison concerns combining the two factors for the specified \(W\).

The relation \(1-2z_1\) gives a one-dimensional simple quotient over the coefficient field.
The initial term is one and the mean of \(\log|1-2e^{i\theta}|\) is \(\log 2\) by the convergent expansion after extracting the factor of modulus two.
The copy of \(B\) preserves the polynomial and coefficient field, so it fixes the class and the corresponding restriction count at the initial cyclic stage.
The orbit of \(e_C\) under \(z_{2^{-i}}\) has length \(2^i\).
For a common period multiple \(2^j d\) with \(d\) odd, taking \(i=j+1\) makes \(z_{d/2}\) fix the image of \(e_C\).
Removing an integral power of \(z_1\) makes \(z_{1/2}\) fix it as well, excluding separation of the indicated pair by these quotients.

### Sources and limits

I checked the cited project arguments at their uses and compared them with the unchanged supporting findings below.
I checked Cohn's division-ring determinant statement directly at §7.10, p. 494 and used the conventions on pp. xvi–xvii as recorded in [C517](../../claims/Yin_C_A0517_v1.md#reduction-of-coefficients).
I accept the source inputs below at their recorded scopes, including the [JZLA20 clarifications](../literature/JZLA20/Yin_U001.md#source-corrections).
For the locally proved word and Magnus calculations I checked the attribution in [R464](Yin_R_A0464_v1.md#sources-and-limits) and [C376](../../claims/Yin_C_A0376_v1.md#a-nonzero-alternating-coefficient).
I found no outstanding source or attribution issue for these uses.
I did not re-audit the original external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0625_v1.md#decision-initial) | The open decision of 2026-12-14T16:05 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0625_v1.md#statement) | Conditions (1)–(2), mixed alternatives, individual stabilizers, both bounds (3), subgroups, equivariant quotients and finite extensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0625_v1.md#argument) | Whole proof including (4)–(9), the common limit, the restricted rings, transfinite induction and the central extension example. |
| [Finding](#finding) | [C624](../../claims/Yin_C_A0624_v1.md#one-coefficient-stage) | Stage rings and discrete calculation, fixed data and matrices, full supports, itineraries, direction, summation and example, with [R575](Yin_R_A0575_v1.md#finding). |
| [Finding](#finding) | [C572](../../claims/Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Restriction, induction, detection, stabilizers and normalization in (5)–(7), with [R517](Yin_R_A0517_v1.md#finding). |
| [Finding](#finding) | [C622](../../claims/Yin_C_A0622_v1.md#statement) | All three support assertions for subsets of finite unions in (1)–(2), with [R572](Yin_R_A0572_v1.md#finding). |
| [Finding](#finding) | [C623 v2](../../claims/Yin_C_A0623_v2.md#statement) | The local order hypothesis, grouping, implication (3) and the cyclic Laurent calculation, with [R573](Yin_R_A0573_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Crossed series, regular rank, positive presentations and prime losses in (5), with [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) | Jump restrictions, telescoping, specialization, the full minor comparison and finite index, with [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C620](../../claims/Yin_C_A0620_v1.md#one-denominator-for-all-powers) | Finite determinant equality in (7) and signs and denominator in (8) before positivity, with [R570](Yin_R_A0570_v1.md#finding). |
| [Finding](#finding) | [C621 v2](../../claims/Yin_C_A0621_v2.md#the-need-for-a-condition-on-units) | The unit condition (U) and the first coefficient calculation used in C623 v2, with [R574](Yin_R_A0574_v1.md#finding). |
| [Finding](#finding) | [Coh06](../../literature/pdf/Coh06.pdf#page=518) | Cambridge 2006, §7.10, p. 494 for elementary transformations and the determinant in the abelianized multiplicative group. |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Coh06b, Theorem 4.1 on bi-ordered groups for the support rules extended to crossed series in C567. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 and [Corollary 6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof) in arXiv v4 for Hughes-free uniqueness and the analytic division closure used in C567. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithms and multiplicativity on units with the summed matrix trace. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#group-fourier-convention) | Haar probability on the dual of the cyclic subgroup and invariance under reversal. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, normalization and scope of the result. |
