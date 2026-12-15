---
author: Yin
---

# Independent review of the greatest Sylvester rank extension across a free group

## Finding

At 2026-12-15T20:13 UTC I completed the independent mathematical inspection for Yin of [C679 v1](../../claims/Yin_C_A0679_v1.md#statement), Git blob `b7a356bad0393ad283c82f4a21b5f2cf78c442c0`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, the [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) and [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) scopes, and access to the rules, necessary mathematical inputs and original sources.
I reported my first findings before reading the upstream project reviews.
I consulted no working drafts, strategy discussions or proposer defenses.

The proof establishes the full statement and the further consequences at their stated scopes.
For each fixed invariant coefficient rank the extension dominates every competing Sylvester matrix rank with that restriction, simultaneously on all finite matrices.
The precision assertion assumes (2) for the original family, and the regular limit requires the indicated convergence on every integral coefficient matrix.
The proof supplies no bound on the weighted sum of deficits in [C663, (2)](../../claims/Yin_C_A0663_v1.md#statement).
This finding makes no Task completion assessment.

### Observations and the free tree

Equation (3) describes a map of presenting cokernels compatible with the specified inputs, since lifts of the finitely many free generators suffice.
Composition gives transitivity, and eliminating \(LC\) and then \(-LD\) in the displayed triangular matrix gives \(r(D)+r([LC\ B])\le r([C\ D])+r(B)\).
Column operations absorb \(BK\).
Thus \(h\) descends to the ordered classes, even when the rank is unfaithful.
Stacking implements the join, while a common lower bound sends the last auxiliary columns of (4) to \(G(K_2-K_1)\).
Adjoining its input separates \(A\) and \(C\) in that block, proving (5).
This calculation needs no exactness assumption on module dimensions.

For fixed preceding sites the loss defining \(f_z\) is the decrease in the increment of \(I_{\{z\}}\) caused by adjoining \(W\).
Modularity and monotonicity therefore make it nonnegative and increasing in \(W\).
Disjoint extra sites cancel and the order restricted to the old sites is uniform, so translates and joins can be compared on one finite support.
The telescoping sum ends at zero conditional value because \(W\le I_E\).
At each positive level the overlaps count every internal edge once, leaving the number of components after the subtraction in (6).
Integration gives (7), hence (1) by comparison with the coefficient observation on \(D^{-1}\).
The one-site trial attains the original rank.
With no basis letters the union expression is \(h(W)\), and a zero matrix or an empty input has a zero trial.

### Rank axioms and the bound on every extension

In (9) each union costs at most two new increments of size \(\delta\), with one omitted because \(Vs\le Ws\) or \(Vs^{-1}s\le W\).
Following paths therefore permits all the translates needed for left multiplication.
In (10) the coefficient at \(w\) after substituting into \(\widehat A\) is \(\sum_z A_{z^{-1}}\alpha_{z^{-1}}(E_{zw^{-1}})\), exactly the coefficient of \(u_{w^{-1}}\) in \(AE\).
Changing \(z\) to \(zg^{-1}\) in the translated formula verifies equivariance.
Composition follows by the same twisted multiplication, and inverse substitution recovers order and value for an invertible matrix.

The split into \(W_0,W_1\) telescopes in \(h\).
In a translated join, allowing independent first-block auxiliary columns enlarges the auxiliary image, giving the direction in (11).
The bottom rows in the triangular comparison annihilate both those columns and the original auxiliaries.
This proves the rectangular triangular inequality, including column restriction with an empty row block.
Independent trials on the two inputs add in every union, giving the other direct-sum inequality.
The invertible shear followed by restriction now gives the right product bound.

For a competing extension \(\rho\), the two maps from the cokernel of \(D\) used in (12) have the same target because \(B u_{s^{-1}}\) and \(B\) have the same image.
The difference folds to zero by \(u_{s^{-1}}u_{s z^{-1}}=u_{z^{-1}}\).
Each required edge \(z,zs^{-1}\) has a unique positive label and orientation.
Given the difference \(Y\) and \(X_z\), the other endpoint is \(X_{zs^{-1}}=u_s(X_z-Y)\), and the reverse step is \(X_z=Y+u_{s^{-1}}X_{zs^{-1}}\).
Starting with zero at each root gives a right inverse on the simultaneous edge inputs over \(S\).
Consequently their join has value \(\sum_s h(J_s)\), with no assumption that \(\rho\) is induced by a representation.
Every comparison through \(W\) that folds to zero sends \(C^\circ\) into the target auxiliary image, so this join has value at most \(h(W)-h_\rho(C^\circ,D)\).
Folding preserves the comparison with \(\widehat A\), proving \(\rho(A)\le\Phi(W)\) for every trial and thus basis independence.

### Localization, comparison and continuity

The meet \(W\wedge Ws\) is supported on \(E\cap Es\).
Replacing \(W\) by \(W'=W\wedge I_{E\setminus\{v\}}\) can lower a meet value only along the unique incident edge of the removed leaf, and there only on one side of the meet.
By (5) its loss is at most \(h(W)-h(W')\), justifying restriction to the finite hull.

After rescaling the target values to preserve \(h\), meeting a trial with \(I_E\) retains its intersection with \(Y\) whenever \(Y\le I_E'\).
This gives \(g_Y(0)=h'(Y)\), \(g_Y(1)=0\) and slope bound \(n|E|\).
The meet of the two intersections in (13) is the smaller target intersected with both trials, and their join lies under the larger target intersected with the trial join.
Modularity then bounds the sum of the new errors by the old sum.
Joining a prescribed lower bound \(Z\) costs no error because \(Z\) attains \((1-t)h(Z)\) for target \(Z'\).
The two neighboring grid comparisons telescope to (14), losing at most one endpoint interval and \(m\eta\).
For each \(Y\wedge Ys\), meeting its trial with \(U_j\) and \(U_js\) costs at most \(3\eta\) in total.
Thus \(m^{-1}\sum_{j=1}^{m-1}h(U_j\wedge U_js)\ge h'(Y\wedge Ys)-n|E|/m-3m\eta\) for each relevant letter.
There are finitely many such letters, so \(\eta=m^{-2}\) proves the reverse comparison without attainment or injectivity.

Projection to either factor and independent padding of trials over the product ring give affinity, including zero weights.
For continuity a fixed trial supplies the upper bound.
On a subnet violating the lower bound the common hull bounds every value, including those of meets, independently of presentation size.
The tails have the finite intersection property, and the ultrafilter argument of [C650 v1](../../claims/Yin_C_A0650_v1.md#choice-and-compactness) applies to these bounded real coordinates.
Constant families preserve \(h\), while all finite lattice identities pass to the family calculation and only a fixed finite set of letters can contribute.
The reverse comparison contradicts the strict deficit.
This uses [R601](Yin_R_A0601_v1.md#finding) only for the unchanged choice and compactness argument.

### Pencils, regular ranks and consequences

On the star the meet with a positive translate is supported at the center.
Moving it back gives \(K_i\le W\) and \(K_i\le P s_i^{-1}\).
Disjointness gives exact cancellation of their values before enlarging the conditioning, and the converse trial has every central meet above \(P\).
This proves (15) also with missing coefficients.
For \(P=I-Q\) the conditioning rows have right support \(\bigoplus_i(I-\alpha_{s_i}(Q))\).
Row subtraction leaves the coefficient row supported on the complementary projection, yielding (16).

I checked [C408 v1, (8)](../../claims/Yin_C_A0408_v1.md#the-smallest-maximizing-projection) with [R350](Yin_R_A0350_v1.md#simultaneous-ranks).
In the enlarged free quotient the off-diagonal expectations vanish by the distinct new letters, while the diagonal supports are the transported copies of the expected kernel support.
On those copies the two restricted ranks are the coefficient row rank and \(d\) times the trial trace.
The [two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) applies even for a diffuse base by [R20 v13](Yin_R_A0020_v13.md#whole-finding).
The spectral cut makes the enlarged expected meet bounded below by \(t/2\) before the bounded-inverse theorem is applied, and the loss tends to zero by normality.
I accept the [BBL21 input and recorded corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) at that reviewed scope without a new audit of its analytic proof.
No denominator enters this portion of C408.

The corner ranks use the trace divided by \(\tau(p)\) and summed on matrix diagonals.
The nontrivial fixed central involution gives \(\tau(p)=1/2\), including for the [specified class in C467](../../claims/Yin_C_A0467_v1.md#the-group).
On each cut \(AQ\) factors through the horizontal row, so both inherited trace gaps are nonnegative and their sum vanishes at the full optimum.
This verifies the extension of the two-letter calculation in [C481, (7)](../../claims/Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test) and [R423](Yin_R_A0423_v1.md#finding) to every finite number of letters.
Right cosets preserve traces and supports by [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), independently of any division-ring hypothesis.
The regular rank itself supplies the opposing bound.
Both signs of a suffix give a triangular pivot with unit diagonal entries or free-letter units, so elimination adds the same identity rank for both extensions.

In the cyclic case translating \(V_i\vee V_i s\) by \(s^{-1}\) gives \(V_{i+1}\).
Conditioning on more translates decreases the increments, and the first increment for an arbitrary dominating trial bounds all subsequent ones.
The limit of the averages is therefore (8).
Removing at most \(dn\) terminal columns costs at most \(dn\) in rank and gives exactly the twisted right multiplication blocks.
Multiplication by a unit power clears negative exponents.
The adjoint reverses products and exchanges the diagonal blocks after permutation, so comparing the adjoint rank with the greatest extension at \(A\) and \(A^*\) gives invariance.
Eliminating the identity pivot gives the stated product lower bound, forcing \(I-VU\) to vanish entrywise by faithfulness when \(UV=I\).
Free lifts of homogeneous units split a twisted presentation, with rank unchanged under inner conjugation.

### Precision

Multiplication by \(e=\ell^{b-a}\) kills the lift errors in (3) and distributes over all blocks of (4).
Thus (17) is well defined, respects the comparisons and lattice operations and scales every value by \(a/b\), even with coefficient torsion.
Deleting unused input columns gives \(I_E\wedge D_L=D_E\) for \(E\subseteq L\).
Extra sites add independently, so both \(W_*\) and \(h_c(W)\) are consistent on larger supports.
The conditional increments are ordinary increments after adjoining \(D_E\), and the proof of (7) needs only their monotonicity, disjoint additivity, translation invariance and the zero terminal increment.
The union formula splits with equality at \(W\) and with a lower bound at every \(W\vee Ws\), proving (18).
Now \(\widehat{eX}\le W_*\le D_E\), precisely the two comparisons required to use (13)–(14) with scale \(b/a\).
This gives the reverse inequality for all trials, including those outside the image of (17).

Swapping the two block columns and eliminating with the central scalar \(\ell\) gives \(A,-\ell^2 A\) on the diagonal, including rectangular \(A\).
At \(a=1\) the second block vanishes modulo \(\ell^2\).
Thus \(2d_a\le d_{a-1}+d_{a+1}\) with \(d_0=0\), as in [C663 v1](../../claims/Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks) and [R614](Yin_R_A0614_v1.md#finding).
The increasing differences are nonnegative and have the same limit as their averages.
Pulling every precision back to the integral ring puts these averages on a common domain for continuity, proving the upper bounds and the two conditional convergence assertions.

### Source coverage

The tree increment comparison in C481 and the projection objective of [C417 v1](../../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) agree with the scopes in R423 and [R359](Yin_R_A0359_v1.md#rank-filtrations).
I checked the new observation arguments directly.
The scalar convexity antecedent is [Jaikin-Zapirain and López-Álvarez, Lemma 1.1](../../literature/pdf/JL20--arxiv-v1.pdf#page=3), as checked in R614.

I read [Csóka, Harangi and Virág, arXiv v3, Theorem 3.1, pp. 10–11](../../literature/pdf/CHV18--arxiv-v3.pdf#page=10) through the random order, edge maximum and counting argument for finite-state block factors on transitive unimodular graphs.
The proof here performs its own finite forest count.
I checked [Jiang and Li, arXiv v2, Theorem 1.1](../../literature/pdf/JL21--arxiv-v2.pdf#page=3) for the right amenable normal extension with a rank-preserving finite approximation system and [Theorem 7.8](../../literature/pdf/JL21--arxiv-v2.pdf#page=26) for affine continuity under weak quasitiling.

I checked [Jaikin-Zapirain and López-Álvarez, arXiv v4, §3.1, p. 12](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=12) and [§8, pp. 43–44](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=43) against the [source unit](../literature/JZLA20/Yin_U001.md#universality).
Their free-group example over \(\mathbb C\) states universality, while Theorem 8.1 asserts maximality among division ranks given a Hughes-free epic division ring over the specified locally indicable crossed product.
An additional direct precedent is Lemma 8.3, which proves that the natural extension of an invariant **integer-valued** coefficient rank to the skew Laurent ring dominates all extensions of that rank.
The present argument proves the cyclic assertion for arbitrary invariant ranks.
These comparisons supply attribution and require no reliance on their proofs.
I found no unresolved source dependency in the reviewed argument and make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0679_v1.md#statement) | All hypotheses and conclusions, including arbitrary cardinalities, both normalized regular cases and every pair of precisions. |
| [Finding](#finding) | [Coefficient calculation](../../claims/Yin_C_A0679_v1.md#the-coefficient-calculation) | Order, presentations, modularity, translations, random ordering, forest inequality and extension on coefficients. |
| [Finding](#finding) | [Rank axioms and maximality](../../claims/Yin_C_A0679_v1.md#the-rank-axioms-and-maximality) | All block and product axioms, edge inputs, folding and domination of every competing extension. |
| [Finding](#finding) | [Localization and comparison](../../claims/Yin_C_A0679_v1.md#localizing-the-infimum-and-comparing-ranks) | Leaf removal, finite differences including scaled maps, pullback, affinity and continuity for nets. |
| [Finding](#finding) | [Pencils](../../claims/Yin_C_A0679_v1.md#a-formula-for-pencils) | Both bounds, regular and central ranks in all shapes, cyclic agreement, adjoint, stable finiteness and cocycles. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_A0679_v1.md#compatibility-between-precisions) | Lift independence, conditioning, both inequalities in (2), convexity and convergence. |
| [Finding](#finding) | [Source comparisons](../../claims/Yin_C_A0679_v1.md#relation-to-other-results) | Methods, stated comparisons and limits of the attributions. |
| [Finding](#finding) | [C650 v1](../../claims/Yin_C_A0650_v1.md#choice-and-compactness) | Extension of the tail filter and bounded coordinate limits. |
| [Finding](#finding) | [C408 v1, ranks](../../claims/Yin_C_A0408_v1.md#rank-functions-from-the-center) | Rank axioms and invariant normalized central cuts. |
| [Finding](#finding) | [C408 v1, (8)](../../claims/Yin_C_A0408_v1.md#the-smallest-maximizing-projection) | Attained formula for arbitrary bounded rows, with no discreteness assumption. |
| [Finding](#finding) | [C408 v1, suffixes](../../claims/Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Finite pencil reduction for both signs. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, trace and range projections only. |
| [Finding](#finding) | [C481 v1](../../claims/Yin_C_A0481_v1.md#two-monotonicities) | Right-generator tree and the increment comparison. |
| [Finding](#finding) | [C481 v1, (7)](../../claims/Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test) | Central cut for the pencil formula. |
| [Finding](#finding) | [C417 v1](../../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) | Projection comparison objective as antecedent. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks) | Triangular calculation for rectangular matrices. |
| [Finding](#finding) | [Entropy and expansion](../../literature/pdf/CHV18--arxiv-v3.pdf#page=10) | Theorem 3.1 and the indicated proof mechanism. |
| [Finding](#finding) | [Amenable extensions](../../literature/pdf/JL21--arxiv-v2.pdf#page=3) | Statements of Theorems 1.1 and 7.8. |
| [Finding](#finding) | [Natural extension](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=12) | Truncated right multiplication in §3.1. |
| [Finding](#finding) | [Universality](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=43) | Free group comparison, Theorem 8.1 and Lemma 8.3. |
