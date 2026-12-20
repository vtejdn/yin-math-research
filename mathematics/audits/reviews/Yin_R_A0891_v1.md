---
author: Yin
---

# Rank transport through graph cuts and the fold over a subgroup

## Finding

At 2026-12-20T11:22 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A0933_v1.md#statement) and [argument](../../claims/Yin_C_A0933_v1.md#argument) of C933 v1 as registered at 2026-12-20T11:17 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and the human scope, with the three Task contracts available for comparison.
I formed the finding without proposer discussions, author defenses or prior findings on this claim.

**Mathematical assessment.**
The argument establishes the extension in (1), the comparison criteria, the graph assertion (3) and both directions of (4) under their stated hypotheses.
The incidence comparisons concern all finite sizes and every projection of the indicated smaller ambient algebra, with the exceptional levels allowed to depend on the input.
The result addresses rank compatibility in [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It gives no general integrality or denominator conclusion for [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I assessed no Task completion.

### Coefficients and conditional maxima

The cocycle identity gives \(z_g z_h=z_{gh}\), and covariance gives multiplication in (1).
For a finite coefficient row \(b\), both \(d=(I+bb^*)^{-1}\) and \(db\) are bounded by the scalar bounds on \(1/(1+s^2)\) and \(s/(1+s^2)\) in polar decomposition.
Regularity puts them in \(B\), and \(d^{-1}\) belongs to \(B\) as well.
Hence bounded Fourier uniqueness applies after left multiplication by \(d\), and the [system argument of C922](../../claims/Yin_C_A0922_v1.md#dimension-and-transport-of-systems) applies to the bounded star algebra.
The difference of the whole and zero-visible kernel dimensions transfers each graph and its single-valuedness by the assumed rectangular ranks.
The image of \(d\) remains invertible, so the extension agrees on all original coefficients.

Rank Cauchy implies measure Cauchy by restricting differences to their kernels.
For the lower semicontinuity step, the [C766 decomposition](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) of \(Y-Y_n\) into a part of norm at most \(\epsilon\) and a part of rank \(o(1)\) bounds \(\operatorname{tr}\mathbf1_{(\epsilon,\infty)}(|Y|)\) by \(\operatorname{rk}Y_n+o(1)\).
Indeed combine \(Y_n\) with the small-rank part in that section's tail bound.
Letting \(\epsilon\) decrease to zero verifies the use for differences from each fixed term.
This and measure completeness give the unique rank limit.
The product bound and [C417 (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) preserve the algebra operations and source regularity and give approximation of projections by range supports.
Uniqueness gives compatibility on subgroups.
Conjugation by \(z_g\) maps the affiliated subgroup algebras onto one another since \(c_g^{\pm1}\) belong to the base.
On ranges this acts by left multiplication, an invertible dimension-preserving map, so both optimization problems transfer under conjugation.

I checked the required portions of [C932](../../claims/Yin_C_A0932_v1.md#the-image-lattice) directly.
The identities for an algebraic inner inverse give the target kernel and image as ranges of the transported idempotents.
Rows of generators preserve joins, and the dimension formula and inclusion then give meets.
Normality extends preservation to arbitrary joins and meets by monotone limits.
The [maximization argument](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) uses supermodularity and monotone continuity on this complete lattice.
Comparing a join and a meet at two levels orders any two respective optimizers, so intervals between extreme maximizing dimensions are disjoint across levels.
This gives uniqueness off a countable set.
Scalar signs split the largest optimizer on direct sums.
The [order comparison](../../claims/Yin_C_A0932_v1.md#descent-of-subspaces) with the identity map and exactness on an image give (5) by conditioning \(P\wedge iV\).

The [integrated tail](../../claims/Yin_C_A0932_v1.md#the-spectral-distribution) recovers the maximum at every parameter, including both endpoints.
Equal values make the smaller maximizer a larger maximizer, hence imply (2) away from the exceptional set.
Splitting (6) at \(s\) bounds the larger objective by the smaller maximum there, and the opposite inequality follows by inclusion.
The distance \(\dim U+\dim V-2\dim(U\wedge V)\) controls changes of each intersection dimension uniformly in the level, justifying density in (6).

### The two rows and the graph

The [crossed product models](../../claims/Yin_C_A0421_v1.md#two-types-of-graphs) satisfy amalgamated freeness separately in the two ambient algebras.
Moving coefficients left preserves the group words.
In the [HNN corners](../../claims/Yin_C_A0398_v1.md#the-two-hnn-corners), opposite stable letters have an intervening centered diagonal entry outside \(K_2\) for \(g,g^{-1}\) and outside \(K_1\) for \(g^{-1},g\).
The target uses \(v_g\) for this calculation.
In (7) the extra diagonal factor with entry \(c_g^{-1}\) is a unit affiliated to the \(K_1\) matrix algebra.
The second diagonal entry \(u_g^{-1}b u_g\) maps to \(z_g^{-1}\Phi_{K_1}(b)z_g=\Phi_{K_2}(u_g^{-1}b u_g)\).
Consequently both rows use the same edge map.
Pulling the second row back sends its second input range by \(u_g\) or \(z_g\), respectively.
Conjugacy of the optimization and direct sums thus give exactly the same two source trials as for the first row.

The [restriction in C399 v4 (11)](../../claims/Yin_C_A0399_v4.md#cutting-a-graph) works before any rank conclusion on the new group.
The off-diagonal units give the stable letter and inverse in the corresponding evaluations, and all split variables are determined.
Setting the unused corner to zero leaves the original summed trace.
The graph \(x\mapsto(x,Dx)\) identifies the first restricted kernel on \(Q\) with the first meet in (8).
Only the restriction involves \(P\), so the two unrestricted kernel projections transport by the image rule.
Left regularization preserves each kernel.
In the [two-row formula](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel), the maximizing support \(Q\) comes from the expectation of the joint kernel projection.
The full-space kernel after restriction adds \(I-Q\), giving full expected support.
Each restricted row rank subtracts its kernel dimension on \(Q\) from \(\dim Q\), leaving the single subtraction in (8).

For either ambient optimizer, the two positive terms admit (5) with the same edge levels almost everywhere, and the subtracted term integrates exactly.
The separate dimensions are bounded and monotone.
At \(P=I\) on the source, equality of both ends of (9) makes the nonnegative loss zero almost everywhere.
A resulting source edge maximizer lies over the indicated rank-closed edge rings.
Its image preserves both meets and the edge dimension, giving the reverse bound to (9) in the target.
Thus all rectangular ranks agree without using a completed map on the new group prematurely.

For a [coordinate image](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), the kernel with visible part zero is unchanged by the input restriction and has the same dimension on both sides by the rank conclusion.
Subtracting it in (9) with \(P\oplus I_j\) gives (6) for the regular closure, then for its rank closure by density.
Transitivity supplies the next incidence in every finite construction.
By the [tree presentation](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions), adding connecting tree paths preserves reduced words of each finite subgraph.
Each algebraic matrix and each finite system representing a regular projection can be tested there with the chosen incidence included.
No single finite subgraph is required to contain an arbitrary rank limit.

### The two implications on copies

Both comparisons on the ray give (3) for the pulled-back data, hence the forward implication.
Conversely the source comparison alone gives the source graph comparison and [C421 (7)](../../claims/Yin_C_A0421_v1.md#tracial-forms-of-the-projection-and-copy-arguments), yielding (10).
The actual group unitaries are indexed by \(\Omega\), while the actions and cocycle factor through the fold.
Finite permutations therefore intertwine the two representations by uniqueness and fix the largest source optimizer for every target input over \(H\).
Disjoint translates of any reduced syllable list outside \(H\) give infinitely many distinct elements.
Square summability forces their fixed Fourier coefficients to vanish, so entrywise subgroup expectation fixes the bounded source projection.
Equation (10) puts it over \(B[H]\).
The intermediate maximum over one copy is consequently the same, which gives (2) for the target.
This includes \(H=J\), when there are no outside syllables.

### Source assessment

The recorded sources suffice for these uses.
I checked the tracial representation and Fourier norm in [Anantharaman and Popa, draft, §5.2, pp. 67–69](../../literature/pdf/AP18.pdf#page=73) and the normal forms and tree conventions in [Diekert and Weiß, arXiv v3, Examples 3.11–3.12 and Remark 3.13(ii), pp. 24–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=24).
The two commuting actions on finite sums give cyclicity and separation for arbitrary discrete groups, and the word tests use only finite paths.
The [Ueda model](../literature/Ued08/Yin_U001.md#ued08-u001) identifies the orientation, with freeness checked by the crossed product normal forms.
I used [FK86, §§1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for finite-trace measure completeness and checked the [regular inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) against the [affiliated column argument](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
For [C7's full support step](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) I checked [BBL21, arXiv v2, Theorems 3.2 and 3.5(vii)](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) and the [trace qualifications](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) in the source audit.
Adjoining the low spectral projection to both kernels gives expected meet at least \(tI/2\), so the bounded inverse hypothesis holds before the small-trace limit.
The trace is normalized only for that theorem and rescaled afterward.
I accepted these established inputs at the stated scopes without re-auditing their full original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0933_v1.md#statement) | All coefficient, action, cocycle and incidence hypotheses, rank extension, both filtrations, arbitrary graphs and conjugates, and the equivalence on countably many copies. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0933_v1.md#argument) | Whole argument through (10), including both criteria for (2), both HNN corners, restricted rows, the two rank bounds, all visible systems, passage to the whole graph and both fold implications. |
| [Finding](#finding) | [C932](../../claims/Yin_C_A0932_v1.md#conditional-dimensions) | Complete image lattice, conditional maxima, order, exactness, direct sums, integrated dimension and projection distance at their uses in (5)–(9). |
| [Finding](#finding) | [C922](../../claims/Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Unique rank-preserving extension and transport of visible systems over the bounded source algebra. |
| [Finding](#finding) | [C421](../../claims/Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Subgroup inclusions and coefficients, tracial graph models, source graph comparison and intersection (7). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Relative inverse continuity, completeness of the projection lattice and approximation by projections. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Tail bound for the fixed-algebra lower semicontinuity step. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Measure completeness under finite trace. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree conventions, incidence conjugations and finite subgraph inclusions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#cutting-a-graph) | Restricted two-row identity (11) before any discreteness argument. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#the-two-hnn-corners) | Both edge corners, stable letter orientation and normal forms. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Maximum for two rectangular rows with common input over a finite tracial base. |
