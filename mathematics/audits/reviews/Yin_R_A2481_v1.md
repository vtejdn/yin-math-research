---
author: Yin
---

# Independent review of the rank estimate for freely labelled incidences

## Finding

At 2026-12-30T01:43 UTC I found the full statement of [C2508 v1](../../claims/Yin_C_A2508_v1.md#statement) proved by the submitted argument through [the initial decision](../../claims/Yin_C_A2508_v1.md#decision-initial), Git blob `ad4038f94238443605eff1f19faae6daf0559d15`.
I was an isolated reviewing agent outside proof development.
I received the fixed proposal and checked it against its named inputs without proposer discussion, defenses or prior findings on the proposal.

The bouquet with identity maps gives the greatest rank, and retraction onto a subset of letters extends every competitor there.
In the expanded equations, solving first for each \(y\) and then for each duplicate \(x\) uses only unit pivots.
The common site coordinate replaces \(x_{wC}\) at the member by \(u_{wC}^{-1}x_w\), giving the two letters in (1) in the required order.
The tree changes of rows and columns leave the coefficients over \(D\) unchanged.
Multiplication of each chord letter on either side by tree words is invertible as a substitution fixing the tree letters.
Thus C983 applies componentwise after restriction to the new chord generators.
On the regular module the dimension of a projected system is the nullity of its full matrix less that of its witness matrix, exactly the right dimension of the projection.
Every right subspace is the image of a basis matrix, giving the full maximum in (5).

The kernel of the equality rows has dimension \(s_v+\sum_{C\ni v}k_{vC}\), accounting for a common \(x\) and independent vertical fibers.
The fibers occupy separate member outputs, so their dimensions cancel in (6).
When \(c_C=0\), the entire member image is that vertical sum.
Testing one incidence and using the zero diagonal gives a lift with \(y=0\) for each projected input.
After deletion the new final image on the old common inputs is contained in the old image, and its further growth costs at most the increase in common dimension, even at a newly isolated site.
The retained trial thus bounds the new nullity from below by the old maximum.
The original positive costs sum to at most \(bN\), leaving at most \(b^2N\) incidences.
Principal compression at degree \(>d\) can only decrease rank and loses at most \(b^3N/d\) from the comparison sum.
Restriction keeps separate labels even for members that become identical.

For (7), the kernel construction needs only bounded shapes and finite complex spans of products at each step.
For a map between good spaces, the loss from \(U_i\cap B_i\) under restriction equals the dimension of its image modulo \(B_l\).
That image embeds in the quotient of \(U_l\cap(B_l+AB_i)\) by \(U_l\cap B_l\).
The ambient dimension changes cancel, so neither score can drop since neither can increase.
Irrationality forces both dimensions unchanged and hence the inclusion for every such map simultaneously.
The integral of the maximizing dimension is the endpoint drop of the finite upper envelope.
At each irrational parameter there are at most \((H+1)^2\) strict improvements per space, and the bad inputs and outputs can be replaced at cost at most \(H\) each.
Consequently one common level and parameter suffice, with loss at most \(H(H+1)^2/J\) per space on average.
Taking \(b^3/d\le\delta/2\) first and then \((1+2d)H(H+1)^2/J\le\delta/2\) suffices since there are at most \(1+2d\) spaces per remaining site on average.

The bounded shapes, fixed diagonal list and finite generators of \(\Lambda\) give finitely many constant stacks and matrices multiplying the variable scalars.
In C2507 the scores use the modulus before the test is selected, and the fixed enlarged coefficient space still supplies normalized bases integral in the auxiliary valuation along any sequence of failures.
Both \(qz\) and \(\sqrt q\,z\) for integral \(z\) reduce to zero since their values are at least \(1\) and \(1/2\), respectively.
The same pivot rows therefore work at both ends.
At a site the constant stack has kernel of dimension \(n_v-r(X_v)\) on the \(x\) columns, so its image bound is the number of selected \(x\) coordinates minus that dimension.
The member image bound counts the selected \(y\) coordinates by the identity block.
Thus each selected coordinate contributes once, with the full-input test covering isolated sites.

The affiliated representation restricts to ordinary division ring rank by elimination, so C1128 gives the required product trace rank.
Killing the second letter in each oriented edge word maps these words to distinct free generators, proving freeness.
For a scalar row \(R\), the multiplier \((1+RR^*)^{-1}\) is invertible in the affiliated ring and gives a row of norm at most \(1/2\).
The labels preserve \(RR^*\), so the same operation works on the twisted side.
Off \(W\) the girth condition and \(n+m\le 2b(N-|W|)\) give exactly the loss in (3) by C2506.
The empty restriction is harmless.
For large \(q\) and the stated choices of \(\delta,L\), a deficit \(\gamma N\) requires \(b|W|\ge\gamma N/2\), hence at least \(\gamma N/(4bL)\) cycles in a maximal disjoint family.
Bounded grouping keeps a finite list of diagonal repetitions and changes the site count by a bounded factor.
Integral group ranks give integral support traces in the actual regular closure by the dimension group argument used in C2504, so every nonzero element has both supports one.

The cited fixed results supply the required inputs at the scopes below.
I checked their applications and the extension of the coordinate argument, taking the established input results as given without a fresh audit of all their dependencies.
These rank bounds alone do not decide the determinant questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2508_v1.md#statement) | All quantifiers of (2) and (3), spatial interpretation, cycle packing, bounded grouping and integral group ranks. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2508_v1.md#argument) | Whole proof from the incidence presentation through approximation, simultaneous local rank tests and all transfers. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank and incidence formula (3) for identity maps over a division ring. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Tensor rank (1) with affiliated coefficients and finitely many free letters. |
| [Finding](#finding) | [C2504](../../claims/Yin_C_A2504_v1.md#decision-reviewed-singular-forest) | Passage from integral complex group ranks to a division ring in the affiliated algebra. |
| [Finding](#finding) | [C2506](../../claims/Yin_C_A2506_v1.md#decision-reviewed-weighted-edges) | Rectangular estimate (2) after row normalization and removal of the cycle hitting set. |
| [Finding](#finding) | [C2507](../../claims/Yin_C_A2507_v1.md#decision-reviewed-simultaneous-pivots) | Bounded kernel bases, simultaneous coordinate selection and reduction in (1) with both \(q\) and \(\sqrt q\). |
