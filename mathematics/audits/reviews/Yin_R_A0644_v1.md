---
author: Yin
---

# Independent review of the integral determinant test for free products

## Finding

At 2026-12-15T21:57 UTC I independently reviewed for Yin the entire [C693 v1 candidate](../../claims/Yin_C_A0693_v1.md#decision-initial) at Git blob `e7a7ee579141733c16c93001e0eb5c816c39f792`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without the proposer's discussions, drafts, defenses or prior verdicts.
I formed my initial findings from the candidate, the [A0007 v4 contract](../../tasks/Yin_T_A0007_v4.md#contract) and the necessary mathematical inputs before consulting the independent reviews of the upstream proofs.

The argument establishes (1)–(3), both versions of the height criterion and the arbitrary free product assertions with the stated quantifiers.
The determinant has the canonical group trace summed on matrix diagonals, and zero singular values contribute zero.
The two formulations of (2) are equivalent as existence statements about heights.
The proof leaves open whether \(D(\Gamma)\) alone suffices for \(D(\Gamma*\mathbb Z)\).
It gives no general implication from hyperlinearity and this finding makes no Task completion assessment.

### Regularizing one row

All kernels and closed images used for heights are taken under integral maps between the regular subspaces of [C676](../../claims/Yin_C_A0676_v1.md#subspaces-and-the-dimension-formula).
The rational flag uses integer coordinates, and arbitrary real changes of metric enter only in logarithms and contractions.
Adding or deleting zero coordinates preserves height by direct sum additivity and permutation invariance.
Thus \(Q_0\) can be treated on the first block alone.

In (5) the isometry \(B^{1/2}D B_V^{-1/2}\) compresses the normalized summand to the one with Gram term \((XD)^*(XD)\) and regularization \(sD^*D\), by [C691 (17)](../../claims/Yin_C_A0691_v1.md#restriction-to-input-coordinates).
For the smaller metric \(B_V=L^*L\), the real orthogonal factor \(LB_V^{-1/2}\) only conjugates the trial, preserving its penalty.
The \(Q\)-pivot in (6) leaves the restriction of \((XD)^*(XD)\) to \(Q^\perp\) plus the positive Schur complement of \(C\).
Monotonicity there gives the lower bound \(2\mathcal P(XD)\), using a decreasing positive regularization if the restriction lacks a bounded inverse.
The height inequality for \(XD\) on its full domain gives \(\mathcal P(XD)\ge h(Q)+h(\overline{\operatorname{im}XD})\ge h(Q)\).

The last component of \(Lx\) is \(B_1^{1/2}\pi x\), so the target trial form on \(\pi x\) is bounded by the source form of \(C\) on \(x\).
The transformed restriction in [C692 (7)](../../claims/Yin_C_A0692_v1.md#changing-the-inner-product) consequently has nonpositive logarithm on its positive singular spectrum.
The first block restriction of \(C\) dominates \(sD_0^*D_0\).
Since \(D_0\) is integral and injective, twice the logarithm on \(Q_0\) of this map equals \(\ell_{Q_0}(D_0^*D_0)\) and is at least \(2h(D_0Q_0)-2h(Q_0)\).
The first block therefore contributes at least \(d(Q_0)\log s\) before the penalty.
Letting \(G_0\) tend to zero removes just its penalty, and the supremum of the other trial gives exactly \(F_{Q_1}(B_1)\) in the lower bound.

The flag hypothesis by itself suffices here.
Quotienting by the first prefix and restricting to the middle blocks preserves their successive Gram metrics by Schur complementation.
Each block rescaled by \(e^{-\lambda_j}\) is stable with determinant one.
For that metric the full lattice attains the minimum slope zero with largest rank, so the assumed flag inequality gives \(F\ge0\) on every such block.
The splitting [C692 (11)](../../claims/Yin_C_A0692_v1.md#a-subspace-and-its-quotient) uses only the height axioms.
Applying it successively and reversing the scalings gives the middle sum even if one assumes no entropy inequality.
The increments are \(r_j\) because \(D\) identifies the kernel intersections and projection modulo the first prefix subtracts the same dimension \(d(Q_0)\) from all subsequent prefix dimensions.
For closed images this follows by subtracting the ranks modulo the two prefixes, as in [C692 (6)](../../claims/Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric).

After subtracting \(\log\det B_V\), a block with \(\lambda_j<\log s\) contributes \(r_j\log s-k_j\lambda_j\), and one with \(\log s\le\lambda_j<0\) contributes \((r_j-k_j)\lambda_j\).
These are precisely (4), with zero contribution from nonnegative slopes.
The formulas agree at the thresholds and include \(s=1\), empty prefixes, a missing middle block and zero corners.
For \(V=0\) the bound is \(m(B^{-1/2}(A+sI)B^{-1/2})\ge0\).
At fixed \(B\) the normalized summand converges in norm as \(s\downarrow0\), so [C691's clipping estimate](../../claims/Yin_C_A0691_v1.md#inversion-and-uniform-bounds) gives the unregularized bound.

### The joint kernel and general matrices

Alternating centered entries from the two group algebras have trace zero by reduced words.
Separate normality extends this to their von Neumann algebras, and entrywise expansion gives freeness over the full scalar matrix base.
Coefficient conjugation fixes the integral Grams and scalar regularization, allowing the real restriction in [C691 (5)](../../claims/Yin_C_A0691_v1.md#positive-summands).
Both factor inclusions preserve the individual intersection dimensions.
The sum \(T+sI\) is invertible, so the full logarithm on the left of that formula is \(\ell(T+sI)\).
The two lower bounds (4) leave one copy of \(\log\det B=\sum_j k_j\lambda_j\), giving exactly (7).

On each prefix \(V\), the dimension of the closed sum of \(P_1\cap V\) and \(P_2\cap V\) is at most \(\dim V\).
Thus \(\delta(V)\le d(P_1\cap P_2\cap V)\le\nu\), since positivity gives \(P_1\cap P_2=\ker T\).
Also \(\delta(V)\le d(P_1\cap V)\).
The negative part \((-\lambda_j)_+\) is the length of the interval of \(t\ge0\) containing block \(j\) in the prefix, and \((\log s-\lambda_j)_+\) is the length left after cutting at \(-\log s\).
On \(0\le t\le-\log s\) the integral of \(-\delta(V(t))\) is at least \(\nu\log s\), and on the remaining interval the integrand \(d(P_1\cap V(t))-\delta(V(t))\) is nonnegative.
All sums are finite, so this gives (3) uniformly in \(B\) before the infimum.
After removing exactly \(\nu\log s\), the positive spectrum gives \(\mathcal P(T)\ge0\) by monotone convergence applied to the difference from \(\log(\|T\|+1)\).
The stacked matrix has half that logarithm, including when both rows vanish.
An empty input has all traces zero.

For each reduced suffix \(w=gv\), substitution in increasing length gives \(z_w=wz_1\).
The first rows therefore have unit triangular pivot and each uses only the factor of \(g\).
The final row and the extra identities use only scalar coefficients, so a row permutation gives two integral rectangular matrices to which the preceding bound applies.
Zero padding preserves the positive singular values if one factor supplies no rows.
The two elimination shears leave the superdiagonal identities intact and reduce the diagonal Schur complements to \(C=A^*A\).
Their off-diagonal blocks are direct sums of fixed matrices, so their norms and inverse norms are uniformly bounded.

The shift on the copies of \(\ker C\) has just one kernel copy, even for \(m=1\), and all its positive singular values equal one.
On the complementary corner back substitution gives injectivity.
The triangular logarithm there is \(m\mathcal P(C)=2m\mathcal P(A)\), allowing \(-\infty\).
The square matrix and all intermediate square matrices have both kernel and range defect of trace \(\nu\) by invertibility of the shears and polar decomposition.
For a shear \(S\) of ordinary determinant one the correction in [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) is a half logarithm of a Gram compression on the complementary projection, using adjunction for a right shear.
Its magnitude is at most \(\nu\log\max(\|S\|,\|S^{-1}\|)\).
This identity is independent of any integral determinant assumption on the product group.
Hence \(0\le 2m\mathcal P(A)+c\nu\) first excludes divergence and then excludes every negative finite value as \(m\) increases.

### Free groups and the equivalences

Right cosets preserve the regular spectral measure on subgroup matrices.
For finite index \(m\) with left coset representatives \(g_i\), the coefficient from \(j\) to \(i\) of a group element \(a\) is \(g_i^{-1}ag_j\) when this belongs to the subgroup and zero otherwise.
This keeps integrality without normality, and the diagonal vector traces of every spectral projection agree by right translation, giving the factor \(m\).
On a finite group the absolute value of the lowest nonzero characteristic coefficient of the integral Gram matrix is the product over its positive spectrum, with empty product one.
The omitted-zero logarithm of the original matrix is the logarithm of that product divided by twice the group order.

The extensions of partial generator shifts also realize their inverses on every edge inside the word ball.
Each suffix of a word of length at most the radius stays inside, so the permutation image separates every such nonidentity word.
In its regular representation the trace of each fixed Gram power eventually equals the free group trace by finite support.
The common norm bound and equal mass give weak convergence on a common compact interval.
The upper semicontinuity in [C641 (a)](../../claims/Yin_C_A0641_v1.md#singular-limits) passes the nonnegative bound to the limit with no kernel convergence assumption.
Finite support covers arbitrary free rank.

By C676 and C692 the bound on \(\Gamma*\mathbb Z\) gives a height whose restriction satisfies the entropy inequality for all the stated complex subspace tests.
Scaling \(B\) by \(t>0\) adds \(d(P)\log t\) on both sides, including the endpoint projections.
This necessity applied to the free group of rank two provides the required height on \(\mathbb Z\) without presupposing sufficiency.
The entropy test implies the flag inequality and the two-row argument with linearization now gives sufficiency in (2), even for trivial \(\Gamma\).
Applying necessity separately and using the same two-row argument gives sufficiency in (1).

Conjugating \(G_1\) by distinct elements of \(G_2\) gives free copies because all intervening differences of consecutive conjugators are nonidentity.
Two additional copies supply an alternating product of infinite order free from the first.
If \(|G_2|=2\) and \(|G_1|\ge3\), the two available copies first give \(G_1*G_1\), where the preceding construction applies.
When both factors have order two, the kernel of \(C_2*\mathbb Z\to C_2\) killing the cyclic generator consists of the words with even involution parity.
Moving the involutions to the right generates this kernel by the two indicated conjugates of the cyclic factor, and alternating nonzero powers expand to reduced words.
The free group bound and finite-index transfer suffice in this exceptional case.
Interchanging the factors gives necessity on both sides.

For \(l\ge1\) and the map \(G*\langle u\rangle\to\mathbb Z/l\mathbb Z\), moving powers of \(u\) rightwards and reducing their accumulated exponents modulo \(l\) gives the claimed kernel generators.
Between successive \(G\)-letters a reduced expression in the proposed factors gives an exponent \(j'-j+ql\) with \(0\le j,j'<l\).
It can vanish only for \(j'=j\) and \(q=0\), excluded between successive letters by reduction.
This proves freeness and includes the single cyclic factor when no \(G\)-letter occurs.
Consecutive distinct conjugators in the other copies have a nonidentity quotient separating the corresponding nonzero powers of \(u^l\).
The resulting \(l\) cyclic groups therefore generate a free group of rank \(l\) in the product of the factors other than the original \(G\).
The cases \(l=0,1\) follow directly by restriction and the hypothesis.
Taking \(l=2\) permits binary iteration with one spare free letter.
Each matrix uses finitely many factors, and the trivial group itself passes the single-group test, covering also the empty family.
With at least two nontrivial factors, restriction to pairs tests every nontrivial factor and closure recovers the asserted equivalence.

### Independent coverage and source attribution

I checked the relationships and bindings of [R642](Yin_R_A0642_v1.md#finding), [R643](Yin_R_A0643_v1.md#finding), [R627](Yin_R_A0627_v1.md#finding), [R423](Yin_R_A0423_v1.md#finding), [R592](Yin_R_A0592_v1.md#finding) and [R458](Yin_R_A0458_v1.md#finding).
Restoring only the initial assessment selection and omitting the later decision in memory reproduced the recorded candidate blob of C691, C692, C676, C481, C641 and C515 respectively.
I reuse this independent coverage only for the free variational identity and compressions, the metric and entropy arguments, the height criterion, the bounded-nullity calculation, the singular limit and the stated comparison with determinant class.
The [C515 statement](../../claims/Yin_C_A0515_v1.md#statement) concerns finiteness under its field hypotheses and supplies no sign assertion here.
I checked the shear and coset arguments directly against their fixed versions and the corresponding findings in [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).

I checked [Haagerup and Schultz, author edition, Proposition 2.24, pp. 22–23](../../literature/pdf/HS07--author.pdf#page=22), including the triangular factorization and conjugacy of the shear to its inverse.
Their Definition 2.1 and Proposition 2.5 apply to bounded operators in a finite algebra with faithful tracial state.
Normalizing a nonzero corner then multiplying by its original trace mass gives the inherited trace formula, including determinant zero.
On the injective corner the ordinary and omitted-zero logarithms agree.
I accept bounded multiplicativity without a fresh proof audit of its foundations.

For attribution I checked [Lück, arXiv v2, Definition 14.14, Example 14.15 and Theorem 14.18(4)–(5), pp. 23–24](../../literature/pdf/Luc22.pdf#page=23) for the finite-group formula and both transfers.
Inversion of group coordinates carries right multiplication by a group element to left multiplication by its inverse, and passing from rows to columns transposes the matrix indices.
The [Schick source unit](../literature/Sch01/Yin_U001.md#sch01-u001) gives the free-group specialization and its [word ball construction](../literature/Sch01/Yin_U001.md#finite-quotient-determinant-proof).
I checked the relevant passages of [Schick, arXiv v2, pp. 2, 4–9 and 19](../../literature/pdf/Sch01--arxiv-v2.pdf#page=6), in particular Theorem 1.21, Propositions 2.4 and 2.7(2), Lemma 6.8 and the [erratum](../../literature/pdf/Sch01--arxiv-v2.pdf#page=27).
For finite rank one can intersect successive finite quotient kernels to get the nested normal subgroups of Proposition 2.4.
Finite quotients are normal amenable extensions of the trivial group, so the correction leaves this specialization intact.
Proposition 2.7(2) concerns Schick's inductively defined class and does not give (1).
For upper semicontinuity I also checked [Balci and Skandalis, arXiv v1, Proposition 1.1, §1.3 and Proposition 2.6(1), pp. 3–5](../../literature/pdf/BS15.pdf#page=3) with the coordinate function and the measure traces on \(C([0,M])\).

I checked Robinson's second edition for [residual finiteness, 6.1.9, p. 164](../../literature/pdf/Rob96.pdf#page=181), [normal forms, 6.2.3–4, p. 170](../../literature/pdf/Rob96.pdf#page=187), [infinite order, 6.2.5(i), p. 172](../../literature/pdf/Rob96.pdf#page=189) and the [Kurosh subgroup theorem, 6.3.1, p. 174](../../literature/pdf/Rob96.pdf#page=191).
In the index \(l\) kernel the numbers of double cosets are \(l\) for \(G\) and one for the cyclic factor, leaving free rank zero beyond the intersections.
The explicit normal form calculation verifies the chosen representatives directly.
These references supplement the attribution of the local arguments.
I checked the relevant statements and applications without a separate full audit of those sources, found no remaining substantive source gap and make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0693_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0693_v1.md#statement) | All quantifiers in (1)–(3), both height tests, arbitrary free products, trivial factors and singular cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0693_v1.md#argument) | Whole proof including (4)–(7), the joint kernel, linearization, free groups and both directions of all equivalences. |
| [Finding](#finding) | [C691 v1](../../claims/Yin_C_A0691_v1.md#positive-summands) | The common real metric, positive summands and (4)–(5). |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_A0691_v1.md#inversion-and-uniform-bounds) | Continuity at a singular summand for fixed metric. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_A0691_v1.md#restriction-to-input-coordinates) | Full column rank in (17) and the Schur comparison in (18). |
| [Finding](#finding) | [C692 v1](../../claims/Yin_C_A0692_v1.md#statement) | Necessity of entropy and sufficiency for the flag estimate. |
| [Finding](#finding) | [Weighted inequality](../../claims/Yin_C_A0692_v1.md#changing-the-inner-product) | Equation (7) for a contractive coordinate projection on the kernel. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_A0692_v1.md#a-subspace-and-its-quotient) | Equation (11) and real block trials under just the height axioms. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric) | Stable block rescaling, quotient dimensions and middle blocks. |
| [Finding](#finding) | [C676 v1](../../claims/Yin_C_A0676_v1.md#statement) | Conditions 1–2, regular subspaces, restriction and integral height inequalities. |
| [Finding](#finding) | [C481 v1](../../claims/Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test) | Repeated pivots and bounded nullity after elimination. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Corrections for each shear including possible divergence. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Ordinary triangular determinants on the complementary corner with inherited trace. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Integral coset matrices and the trace multiplier. |
| [Finding](#finding) | [C641 v1](../../claims/Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity in (a) at fixed mass and common norm bound. |
| [Finding](#finding) | [C515 v1](../../claims/Yin_C_A0515_v1.md#statement) | Scope of the determinant class comparison. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Finite-group normalization, finite index restriction and induction. |
| [Finding](#finding) | [Sch01](../literature/Sch01/Yin_U001.md#sch01-u001) | Free group bound, finite quotients and scope of the correction. |
| [Finding](#finding) | [BS15](../../literature/pdf/BS15.pdf#page=3) | Upper semicontinuity of the logarithm with zero omitted. |
| [Finding](#finding) | [Rob96](../../literature/pdf/Rob96.pdf#page=187) | Free groups, normal forms, infinite order and subgroup decompositions. |
