---
author: Yin
---

# Independent review of filtrations in the rank closure

## Rank filtrations

At 2026-12-13T01:41 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-13T01:33](../../claims/Yin_C_A0417_v1.md#decision-rank-filtrations).
I received the fixed work, the human research objective and the review assignment in a separate context.
I took no part in development or repair and read no drafts, development dialogue or proposer defenses.
I reconstructed the proof and its inputs and reported my first findings before consulting prior review conclusions.
I then compared the unchanged inputs with the earlier findings identified below.

The [argument](../../claims/Yin_C_A0417_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0417_v1.md#statement), including the equivalence with the kernel test, the two distinct graph conclusions, both directions in (6) and both possible regimes in (7).
I found no unresolved mathematical dependency.
The proof uses the rank closure at three different points where an argument based on discrete dimensions would require extra hypotheses.
These are the attainment of the maxima, the join of the window supports and the return from the completed bimodule.

### Rank limits and extrema

Under the [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) right cosets carry identical copies of the smaller regular representation.
This preserves the group trace, spectral supports and relative inverses and reflects units, as checked in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
Only this part is used, with no division-ring hypothesis.
I checked the [regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) with the [source checks in R350](Yin_R_A0350_v1.md#source-completeness-and-limits).
The general tracial affiliated algebra and expectation results there apply also to uncountable groups.
The positive definite involution is inherited, and a rectangle may be placed in one off-diagonal block of a square matrix to obtain its actual relative inverse.

An entry has rank at most that of its matrix by coordinate compression, and the matrix rank is at most the sum of the entry ranks.
These comparisons and the product bound give joint continuity in each fixed size.
In (8), \(B^*(I-BB^\dagger)=0\) and \((I-A^\dagger A)A^*=0\).
The remaining parts of the last two terms are \(A^\dagger(I-BB^\dagger)\) and \(-(I-A^\dagger A)B^\dagger\).
Adding the expanded first term gives precisely \(A^\dagger-B^\dagger\), with rank at most \(3\operatorname{rk}(A-B)\), including singular and zero matrices.
Thus the rank closures contain the relative inverses of their matrices and the supports of rank approximants converge to the respective supports.
This gives projection approximation and continuity of finite joins and meets.
In an increasing net of projections the rank distance to the join is the trace difference, which tends to zero by normality.
Taking the net of finite joins proves arbitrary join closure, and complements give meets.

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
In the finite system for a relative inverse, the output lies on the initial support and the residual is killed by the adjoint, forcing the correct output even if a lifting variable is nonunique.
For the coordinate image \(W\) of \(\ker X\), any lift of a vector in \(W\wedge p\) already satisfies the restriction \(p\oplus I_j\).
The kernel of coordinate selection on this restricted module is precisely the auxiliary kernel of \(X'\).
Polar decomposition gives the subtraction of \(\nu(X')\), including zero for an empty auxiliary block.
At the identity input the projection trace group is therefore \(\Lambda(J)\).
A finite denominator gives the lower bound \(1/d(J)\) on nonzero ranks in \(R_J\), hence \(E_J=R_J\).
The subgroup denominator then divides this denominator, so the two notions of agreement coincide by the finite set of crossings in C399 v4.

The inclusion \((W\wedge p)\vee(V\wedge p)\le (W\vee V)\wedge p\) and the two-projection dimension formula give supermodularity.
For \(V\le W\), adjoining \(W\wedge p\) to \(V\) shows that the intersection trace increases by at most \(\operatorname{tr}(W-V)\).
This proves continuity along monotone nets.
The nonnegative loss from the supremum is subadditive under finite joins and under finite meets by supermodularity.
The tail joins of the chosen sequence have losses tending to zero, so their meet attains the supremum.
Arbitrary joins and meets of maximizers again attain it, also in a restricted lattice.

At \(s<t\) the two optimality inequalities bound \((t-s)\operatorname{tr}(V-W\wedge V)\) by zero, forcing \(V\le W\).
Distinct extreme traces at one parameter leave an open interval disjoint from all the others, hence only countably many parameters can have multiple maximizers.
The exceptional sets may be taken separately for each input.
In fact the largest maximizer at \(t>0\) is the decreasing limit along \(s\uparrow t\), since the limit dominates each maximizer at \(t\) and attains the value there by monotone continuity and the uniform bound on the traces.
Thus agreement almost everywhere for an input also determines its largest maximizers throughout the open interval.

The bounds on the value difference give the integral of the decreasing trace by upper and lower sums.
For the problem below \(W\), comparison with the unrestricted largest maximizer by meet and join places the restricted maximizer below it.
The two endpoint values give (9).
Block signs fix the largest maximizer, so the diagonal sum rule holds even at ties.
Equality of the value functions implies equality of the generic optimizers by inclusion and uniqueness, and the integral formula gives the converse.
Splitting (10) at \(s\) bounds its right side by \(s\operatorname{tr}W+\phi_K(p,s)\).
This proves the remaining implication and gives transitivity and restriction to intermediate ambient groups.
Approximation of \(W\) by regular projections is legitimate by continuity of finite meets and domination by the matrix size.

For \(p=s(\mathbb E_K(W))\), faithfulness after compression shows that \(p\) is the least subgroup projection above \(W\).
Equality in (10) forces \(W\le p_t^K\) almost everywhere, hence \(p\le p_t^K\), and (9) forces equality there.
For the graph of \(z\), the first column is \((a,za)^{\mathsf T}\) with \(a=(1+z^*z)^{-1}\) an affiliated unit.
The resulting entries over \(E_K\) recover \(z=(za)a^{-1}\).
If \(Xy=0\), multiplication by \(y^\dagger\) gives \(X\operatorname{lp}(y)=0\).
The indicated subgroup projection \(q\) dominates this support by complementation.
Thus the original tensor is represented by \(X,qy\), hence by \(Xq,y\), giving zero in the algebraic tensor product of (3).

### Graphs, copies and the kernel test

I checked [the two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) with [R20 v13](Yin_R_A0020_v13.md#whole-finding) and the [BBL21 trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
For bounded rows with joint kernel \(P_0\), right restriction to \(Q_0=s(\mathbb E(P_0))\) gives the full-space joint kernel \(P_0+I-Q_0\) with full expected support.
For an invertible expected meet, the two positive complements at zero have shifted kernels containing that meet.
Bimodularity forces both shifts to vanish, and the trace identity uses the normalized state before restoring the original scale.
For mere full support, adjoining the spectral cut below \(\epsilon\) to both projections gives an expected meet at least \(\epsilon I/2\).
The trace of the cut tends to zero and bounds the original join defect.
Subtracting the complementary kernel proves attainment at \(Q_0\), including \(Q_0=0\).
For arbitrary trials the rank of the stack is at most the sum of the two ranks.

For (11) I checked [the cut before rounding](../../claims/Yin_C_A0399_v4.md#cutting-a-graph) and [the free models](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
Splitting a product introduces a uniquely determined coordinate, and the common variable for the two summands is determined too.
Attaching the original coordinates by \(Jx=y\) places the restriction \(py=y\) in the trial, leaving the first kernel projection over the vertex regular ring.
Each complete row \(L\) can be bounded by left multiplication by the affiliated unit \((I+LL^*)^{-1}\), which preserves every right-restricted kernel.
These steps precede any use of condition (H).

For an amalgam the two vertex algebras are free over the edge algebra by normal form.
In the HNN model the centered second factor is off diagonal.
Between opposite stable letters the centered diagonal monomial from the first factor lies outside \(C_2\) for \(t\,x\,t^{-1}\), and outside \(C_1\) for \(t^{-1}x\,t\), even with adjoining \(C_1\)-multipliers in the latter case.
This verifies the needed freeness also for coincident incidences.
The unused input corner is forced to zero and the trace sums both corners.
Conjugating the second row back changes the trial into \(q_1\oplus t q_2t^{-1}\).
The isomorphism by \(t\) preserves the rank closure and the objective.
Consequently both rows use the same filtered trial almost everywhere, by the two incidence hypotheses and the direct sum rule.
Equation (9) bounds both positive intersection terms and integrates the subtracted trace exactly.
The intersection traces are monotone before subtraction, and each new trial is bounded in value by \(h_X(p_u^A)\).
This proves (12).
Using \(p\oplus I_j\) fixes the auxiliary identity, so subtracting \(\nu(X')\) proves (10) first on \(R_G\), then on \(E_G\).

Each successive attachment uses transitivity through the preceding groups.
The [tree conventions](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) and [R341 v3](Yin_R_A0341_v3.md#whole-finding) allow arbitrary quotient graphs and actions with kernel, without inversions.
Finite connected subgraphs with the connecting tree paths retain their reduced words and vertex injections.
One such subgraph contains any given regular expression and the tested vertex or edge.
The filtered subgroup input is unchanged under enlargement.
The limit in \(E_G\) is taken only after the finite-expression argument.

The graph evaluated with the rank closures contains \(\mathbb CG\) and lies in the regular ring \(E_G\).
Thus its regular closure \(R'\) satisfies (4).
The support assertion already proved for the entire \(E_G\) gives (H) on every matrix projection over \(R'\).
I reuse [C398, parts 1–3](../../claims/Yin_C_A0398_v1.md#conclusions) with [R340](Yin_R_A0340_v1.md#whole-finding) for the embeddings and universal localizations, both factorization statements, rank, projectives and homology.
The coefficient hypotheses hold by subgroup inclusion, regularity and conjugation.
If \(R_C=E_C\) separately at each edge, (H) also holds for the original coefficient rings with target \(R_G\).
Their two surjections on \(K_0\) then give finite integer combinations of vertex dimensions by extension of split summands to \(U_G\).
The coordinate formula and subgroup inclusion give (5) in both directions for the additive groups.
If every vertex satisfies \(D_{A_v}=R_{A_v}\), the original graph generators are in \(D_G\) and generate a ring containing \(\mathbb CG\).
Its division closure is \(D_G\), hence \(R_G\) by C398.
No such return to the original coefficients follows here from (4) alone.

The ray of copies now gives (2) and the kernel test from equality for \(K\le J\).
Conversely under (2) the largest optimizer in the ray is invariant under every finite permutation.
A reduced word outside \(K\) has infinitely many distinct images on disjoint lists of indices.
Square summability of the entries forces support on \(K\), so (2) puts the optimizer over \(E_K\).
The intermediate values over \(E_J\) must coincide.

For the converse from the kernel test, let \(J_0\) select coordinates of a group-ring kernel projection \(P_0\).
Restriction to \(K\) commutes with coordinate selection, and taking a closure before a bounded map does not change the final image closure.
Thus the support for the resulting projection is \(\operatorname{lp}(J_0s(\mathbb E_K(P_0)))\).
The test therefore covers every projection over \(R_\Omega\), including the meet of the two copies in (13).
The two disjoint lists generate free sides over \(K\).
Both restricted ranks of \(I-P_i\) at \(V\) equal \(\operatorname{tr}V-\operatorname{tr}(P\wedge V)\), so the expected support of the meet attains (13).
This also covers \(J=K\).
The kernel of \(P-V\) splits orthogonally into the common range and the common kernel, giving the stated rank formula.
Hence \(Q\) minimizes the distance to \(P\) among all subgroup projections.
For a projection \(p\) over both \(E_\Omega\) and \(M_K\) this gives
\[
   \operatorname{rk}(p-Q)\le\operatorname{rk}(p-P)+\operatorname{rk}(P-Q)
                     \le 2\operatorname{rk}(p-P).
\]
Approximation now gives descent for \(p\) and then (2) by graph projections.
No continuity of expected support in the rank metric is required.

### Amenable actions and the quotient hierarchy

I checked [C411](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) and [R353](Yin_R_A0353_v1.md#amenable-actions) for the unchanged window and stabilizer calculations.
Choose a Følner component in one orbit, which may depend on the tolerance.
The closed span of all finite-window solutions is right invariant because a right translation conjugates the stabilizer to another point stabilizer.
For its projection \(p_0\le p\), comparison of the compressed range and kernel dimensions in C411 (8) gives
\[
  0\le\operatorname{tr}(p-p_0)
       \le \frac{|SF\setminus F|}{|F|}\operatorname{rk}(A).
\]
Here \(1\in S\), and the diagonal traces agree by right translation.
This proves density without countability or a denominator bound.

For \(K=W_x\) and \(B=L\cap K\), each selected coset satisfies \(g_cK\cap L=g_cB\).
Taking all selected coordinates together retains their correlations.
With \(I\) extension by zero, \((I^*q)(I^*q)^*=\mathbb E_B(q)\), so the stabilizer hypothesis puts the support over \(E_B\).
The closed right \(L\)-span of the lifted columns in C411 (9) is the closed linear span of the right \(L\)-translates of the restricted solutions.
An empty selection contributes zero.
The join of these range supports is over \(E_L\) by arbitrary join closure.
This replaces the finite trace gap used in C411.
Coordinate selection then gives the assertion on \(R_W\).

The fold preserves amenability since each finite test set has finite image with bounded multiplicities.
For \(V=f^{-1}(J_x)\), conjugation back by \(u\) identifies each incidence of the ray with the required pair at \(f(u)^{-1}x\).
In particular the identity edge gives equality for \(K\cap V\le V\).
Applying the window argument to \(\Omega\) now supplies the test on \(R_\Omega\), which suffices by (13).

For (6), restricting either action and taking intersections and quotient images for extensions proves subgroup closure at each stage of \(\mathcal A\).
The trivial quotient is immediate.
At an amenable action the preimage of each stabilizer contains \(N\), so the tested intersection in \(N\) is always \(K\cap N\).
At an extension one first uses the preimage of the normal subgroup, then uses that preimage as the new kernel.
Limits use earlier stages.

For a graph quotient, on the tree of copies the incidences of \(\Omega_x\) are the inclusions of the intersections with \(K\) in \(\pi^{-1}((J/N)_w)\) at \(w=\rho(u)^{-1}x\).
The quotient on that side is an earlier vertex group and the starting intersection is again \(K\cap N\).
On the quotient tree \(\rho\) maps \(\Omega_x\) onto \((J/N)_x\) with kernel \(V\subseteq\Omega_e\).
Induction here starts from \(V\le V\).
Both uses lower the quotient stage, giving the two graph localizations before any assertion about \(E_\Omega\cap U_K\).

### The completed bimodule and the derivation

I read [Thom, arXiv math/0607263v1, §§1.1 and 2.1, pp. 1–3](../../literature/pdf/Tho08c--arxiv-v1.pdf#page=2).
His global convention assumes separable preduals.
The two-sided compression formula on p. 2 and the quotient of Cauchy sequences by null sequences in Definition 2.4 on p. 3 give the constructions used here.
I checked the required estimates directly for arbitrary cardinality.
Joins on the two sides give subadditivity.
The signed flip respects \(B\)-balancing and swaps the two tests, giving an isometry.
For left multiplication by \(a\in U\), the left support of \(ap\) replaces \(p\) without increasing its trace, while the left support of \(a\) bounds the distance independently of the input.
The right estimates follow by the flip.
These bounds give joint continuity and the extension of both actions.
The decomposition \(m=pm+(1-p)mq\) under compression vanishing in the completion still bounds the distance by \(\tau(p)+\tau(q)\).

For (14) the right \(B\)-linear row \(a\) and column \(c\) express precisely the compressed difference in the algebraic tensor product.
Every finite presentation over \(B\) splits at its image by a rectangular inner inverse.
Finite sets of generators and relations supported there form a directed system giving any module, so tensoring with the left \(B\)-module \(U\) preserves the injection \(\operatorname{im}a\hookrightarrow U\).
Right exactness for the quotient of \(B^2\) by \(\ker a\) therefore gives \(c=Vy\) with finitely many columns in \(\ker a\).
For the first row \(r\) of \(V\), \(e=rr^\dagger\) fixes \(1-q=ry\).
Thus \(1-e\le q\), while \(Vr^\dagger=(e,b)^{\mathsf T}\) yields \((1-p)(ze-b)=0\).
The two summands in \(z-b=z(1-e)+(ze-b)\) have ranks at most \(\tau(q),\tau(p)\) respectively.
An empty family forces \(1-q=0\) and permits \(b=0\).
Taking the infimum proves (14).
For \(z\in U_K\), zero distance in the separated completion therefore gives \(z\in E_K\) because the subgroup rank is unchanged and \(E_K\) is closed there.
This argument uses neither exactness of completion nor an algebraic splitting of \(B\hookrightarrow U\).

Differentiating \(a=pa\) gives \(\delta(a)=\delta(p)a+p\delta(a)\).
The complementary compression on the left by \(1-p\) and on the right by \(1-q\) kills both terms for the actual left and right supports.
Their equal traces give (15).
Additivity makes this a uniform Lipschitz bound on differences.
The product rule and involution survive passage to the rank closure by continuity.

For the triangular maps I checked the [square-zero extension and inverse rule](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) with the [primary-source check in R341 v2](Yin_R_A0341_v2.md#source-verification-and-limits).
Two solutions \(b,c\) of the four relative inverse equations satisfy \((ab)(ac)=ac\) and \((ac)(ab)=ab\).
Selfadjointness gives \(ab=ac\), and similarly \(ba=ca\), hence \(b=c\).
This needs no positivity in the triangular target.
Conjugation by a triangular group unitary preserves the involution.
The edge relations therefore extend from group algebras to the regular closures by uniqueness and then to the rank closures by (15).
Every localization pivot has invertible first component in \(U\), so the second component \(-T^{-1}CT^{-1}\) gives a two-sided inverse.
Uniqueness in the universal property preserves the inclusion in the first component and the involution of the map.
Consequently the derivation extends to \(R'\) and then to \(E_A\) by (4) and (15).

The prescriptions on the copies agree on \(\mathbb CK\) by balancing.
For \(c=uau^{-1}\) the two terms from differentiating \(u,u^{-1}\) are \(\delta(u)u^{-1}c-c\delta(u)u^{-1}\).
This gives the stated minus sign in the implementer, which remains skew since \((\delta(u)u^{-1})^\#=u\delta(u^{-1})=-\delta(u)u^{-1}\).
Hence the conjugate vertex restrictions extend by inner formulas.
Applying the extension first to each \(\Omega_x\) and then to \(\Omega\) preserves the original prescriptions.

A regular approximant \(w\) uses only finitely many copies.
Uniqueness at each inverse gate gives the inner derivative on \(w\) and zero on its disjoint translate \(w'\).
The permutation fixes \(z\in U_K\) and preserves rank, so \(\operatorname{rk}(w-w')<2\varepsilon\).
Equation (15) costs a factor of two, and replacing \(w\) by \(z\) in the two tensor legs costs less than \(2\varepsilon\) in total.
Thus the distance of the same tensor \(z\otimes1-1\otimes z\) to zero is less than \(6\varepsilon\) for every \(\varepsilon>0\), even though the derivation varies.
Equations (14) and (2) complete this induction.

For the reverse implication the quotient \(K/(K\cap N)\cong\pi(K)\) belongs to the class by subgroup closure.
The proved direction with starting inclusion the identity gives equality for \(K\cap N\le K\).
Transitivity with \(K\le J\), then restriction of the ambient group to \(N\), gives the desired pair.
Taking \(N\) trivial gives all subgroups of a member of \(\mathcal A\), since a projection in the trial lattice maximizes uniquely for \(0<t<1\).

### Center-valued comparison and the three questions

A central projection of \(E_J\) commutes with the group, so its square-summable coefficients vanish off \(\Delta\).
Equation (3) puts it in \(E_\Delta\).
For a finitely generated subgroup of \(\Delta\), the center has finite index \(k\) by intersecting the centralizers of the generators.
The coset determinant in [C399 v4](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) kills a commutator product \(g\) and takes the central element \(g^k\) to \(g^{k^2}\).
Torsion-freeness makes the subgroup abelian.
The support of each nonzero element of \(\mathbb C\Delta\) generates such a free abelian subgroup.
Successively excluding the zero sets of the nonzero polynomial coefficients and then the finitely many roots in the last variable gives full support on its torus.
Thus the fraction field is the regular closure and is rank closed since nonzero differences have rank one.
There are no nontrivial central projections in \(E_J\).

The join of all conjugates of the scalar coordinate range supports of \(P\) is the smallest central projection supporting \(P\), hence \(s(T(P))\) by faithfulness on central cuts.
It belongs to \(E_J\) by arbitrary join closure, so every nonzero \(P\) over \(E_J\) has full central support.
A chain of families of matched subprojections has its union as upper bound.
Subtracting the joins of a maximal family preserves the trace difference by normality.
If both remainders survive, their central supports overlap.
The [overlap argument in C409](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences) then gives a nonzero product using a rectangle with one group entry.
Its two supports lie under the two remainders and have the same center-valued trace by polar decomposition on each central cut.
They lie over \(E_J\) by matrix regularity, contradicting maximality.
The resulting comparison holds across all matrix sizes.
If \(T(P)\) had two distinct spectral values, a positive rational \(j/k\) between them would make \(kT(P)-j\) have spectrum of both signs, contradicting comparison with \(I_j\).

I checked [C409, (2)–(3)](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) and [R351](Yin_R_A0351_v1.md#nilpotence-index) at \(H=G=J\).
The quotient is free of rank zero and every character of the center now reads precisely the same additive group \(\Lambda(J)\).
Thus in the finite case every character denominator is \(d(J)\), whose maximum is the scalar nilpotence bound.
If \(d(J)=\infty\), a finite bound would give a uniform grid \(m^{-1}\mathbb Z\).
Every subgroup of this grid containing \(1\) has the form \(d^{-1}\mathbb Z\) with \(d\) a positive divisor of \(m\), a contradiction.
Conversely finite \(d(J)\) gives such a grid and forces a finite nilpotence bound by C409.
This proves (7) for scalars in \(R_J\), including the index one of zero.
No nilpotence assertion over \(E_J\) is needed when \(d(J)\) is infinite.

For finite \(d(J)\) the positive trace gap splits the regular module into finitely many simple summands.
Each central idempotent equals its range projection since it commutes with that projection, so there is only one simple block.
In a block of size \(s\) the equivalent minimal summands have rank \(1/s\), and diagonal reduction gives only multiples of \(1/s\) in all matrix sizes.
The coordinate trace formula yields \(s=d(J)\).
The sole block identity belongs to \(D_J\), which is precisely condition 2 in [C412](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring).
I reuse [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks) for its implication \(D_J=R_J\), with the required finite denominator now established.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) I checked [C131](../../claims/Yin_C_A0131_v1.md#statement) and the [later independent verification](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The original [R165](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
[Jaikin-Zapirain, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the algebraic equalizer for \(R_G\) by epicity and the dominion of a regular ring.
Balancing telescopes along words and their inverses.
Clearing both outer legs including the same \(u\) and negating the finite-rank tuple gives the prescribed sign \(sP_e b-aP_e t\).
Conversely the two \(L^2\) legs of a finite-rank tensor belong to the affiliated ring and cancellation of the outer units gives the tensor equality for that \(u\).
Thus the unrestricted equation detects \(D_G\) for every affiliated input and every finite generating marking in the stated cases of equality of closures.
The witnesses are existential for each input.
This does not decide deletion for arbitrary finitely generated torsion-free groups.

The unnormalized trace matches [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
The proof supplies neither \(d(J)=1\) nor a group with \(d(J)>1\) under torsion-freeness.
The nilpotence bound in \(R_J\) alone supplies no pair of nonzero elements of \(\mathbb CJ\) with zero product for [A0002](../../tasks/Yin_T_A0002_v1.md#contract).
This review makes no Task completion assessment.

### Source coverage

I found the declared proof inputs adequately supported at the scopes used.
I inspected the cited passage of Thom directly and reused the indicated edition-specific source checks for the other declared inputs.
I did not re-audit the complete external proofs.
The 01:33 candidate proves (8) directly.
For attribution I subsequently checked [Li, Lemma 13, p. 196](../../literature/pdf/Li09.pdf#page=8) in the published 2009 article.
For Moore–Penrose invertible elements of a unital \(C^*\)-algebra, substituting \(b=A,\ a=B\) and ordering the terms first, third, second gives exactly the displayed identity in that setting.
Li attributes the matrix identity to Wedin in [reference 18, p. 198](../../literature/pdf/Li09.pdf#page=10).
I did not inspect Wedin's full text.
The rectangular affiliated calculation above establishes the required extension independently of that attribution.
I make no priority determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Rank filtrations](#rank-filtrations) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Rank filtrations](#rank-filtrations) | [Statement](../../claims/Yin_C_A0417_v1.md#statement) | All four conclusions, subgroup and matrix quantifiers, both graph coefficient choices, kernel test, cardinalities and both regimes in (7). |
| [Rank filtrations](#rank-filtrations) | [Argument](../../claims/Yin_C_A0417_v1.md#argument) | Whole proof, including (8)–(15), arbitrary joins, both graph cuts, window supports, rank completion, both tree actions, the central comparison and the Task consequences. |
| [Rank filtrations](#rank-filtrations) | [Regular closures](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Inherited involution, finite matrices, actual supports, relative inverses and the rank metric. |
| [Rank filtrations](#rank-filtrations) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings, ranks, relative inverses and actual units. |
| [Rank filtrations](#rank-filtrations) | [Finite filtrations](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coordinate images, trace groups, finite denominator comparison, graph formula before rounding and the finite-index center argument. |
| [Rank filtrations](#rank-filtrations) | [Two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | General free sides, full expected support, attainment at the expected support and the duplicated projections. |
| [Rank filtrations](#rank-filtrations) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Free models, the two checks of (H), parts 1–3 and their use in (4), (5) and the triangular extensions. |
| [Rank filtrations](#rank-filtrations) | [Trees](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Graph presentations, subgraphs and stabilizers for actions without inversions, including actions with kernel. |
| [Rank filtrations](#rank-filtrations) | [Amenable actions](../../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Definitions, windows, permutations, quotient stages, both tree actions and the algebraic part of the derivation argument. |
| [Rank filtrations](#rank-filtrations) | [Nilpotence](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Overlap of central supports and the character denominator criterion at the trivial quotient. |
| [Rank filtrations](#rank-filtrations) | [Block ranks](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Single-block implication at finite denominator. |
| [Rank filtrations](#rank-filtrations) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs with existential witnesses for each finite generating marking where the closures coincide. |
| [Rank filtrations](#rank-filtrations) | [Thom, §2](../../literature/pdf/Tho08c--arxiv-v1.pdf#page=2) | Bimodule rank and separated completion, with the local proofs checked for arbitrary cardinality. |
| [Rank filtrations](#rank-filtrations) | [Bergman and Dicks](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the square-zero extension and inverse rule. |
| [Rank filtrations](#rank-filtrations) | [Li, Lemma 13](../../literature/pdf/Li09.pdf#page=8) | Perturbation identity for Moore–Penrose invertible elements and its attribution, separate from the affiliated proof. |
