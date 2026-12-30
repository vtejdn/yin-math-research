---
author: Yin
---

# Independent review of local orders and circuit ranks in C2513

## Finding

At 2026-12-30T02:34 UTC I found the full statement of [C2513 v1](../../claims/Yin_C_A2513_v1.md#statement) proved by the submitted argument through [the initial decision](../../claims/Yin_C_A2513_v1.md#decision-initial), Git blob `cb2afc404a3bb3fe5eeecd92cd2052a0a0bd4511`.
I reviewed it as an isolated agent with no role in developing the proof.
I received the fixed proposal and its permitted inputs without development discussions, defenses or prior findings on the proposal.
I checked the cited results at the interfaces below, including the arguments adapted here.
This review leaves the underlying general rank theorems as established inputs and does not decide A0006.

The site equality rows identify \(u_{wC}x_{wC}\) with the common input at \(w\).
Eliminating \(y_{vC}\) therefore inserts exactly \(F^C_{vw}u_{vC}u_{wC}^{-1}\).
The gauge change in C2508 still gives one common trial per incidence in [C983 (3)](../../claims/Yin_C_A0983_v1.md#incidence-formula).
At zero excess the output slot at \(v\) on that incidence alone equals \(y_{vC}\), so every such \(y_{vC}\) belongs to its vertical fiber.
Deletion allows the old common inputs with zero deleted coordinates in \(y\), and the last site image can grow by at most the dimension gained in common inputs, even upon isolation.
Thus deletion preserves or increases the trial objective.
Nonnegative maximal nullity bounds the sum of the positive integral excesses by \(bN\), leaving at most \(b^2N\) incidences and a compression loss at most \(b^3N/d\).

The change \(x'=q^t x\) transports both uses of each trial together.
At the member alone, scaling the entire input pair by \(q^{-s_w}I\) preserves every right subspace by centrality.
The invertible row scaling cancels this factor on \(y\) and preserves image dimension.
The minimum exponents on present \(A\) and \(B\) terms are bounded below by \(t\) and \(1-(2b-1)t\), respectively.
This calculation permits different orders at a common site.

The fixed complex span of one, the diagonal list entries and generators of \(\Lambda\) contains all rescaled coefficients.
With bounded degree, C2508's approximation with loss \(\delta/(2(1+2d))\) per space suffices before any coordinate selection.
For each positive rational exponent \(p/k\), the identity \((q^{p/k})^k=q^p\) gives strictly positive value in C2507's auxiliary valuation, even after multiplication by any nonzero varying integer.
The finite list of tests therefore has the same simultaneous choice of integral normalized bases as in that proof.
The constant site stack has kernel dimension \(n_v-r(X_v)\) on its repeated input coordinates, and the member stack projects onto all \(y\) coordinates.
The two counts charge each selected coordinate once, with the full-input test at isolated sites.
Together with the compression loss this proves (2).

In a merge of \(j\) members the distinct connecting sites save at least \(j\) vertices and one deletion breaks at most one indicated connection.
This preserves connectivity after deletion and the inequality \(e-h+1\ge(e-1)/(K-1)\) since \(j\le K\).
The first crossing of \(R\) has at most \(K(R-1)\) sites, and taking induced edges preserves the bounds.
On the remainder, incidence girth ensures a unique member per edge, and the common order restricts to each member.
C1128 identifies the free rank with the spatial rank, so C2509 costs at most \(5b/(L+1)\) per remaining site even when (2) uses \(\max(b,R)\).
This yields (8), also immediate for an empty remainder.

Grouping by copy puts \(X\) on the original diagonal blocks, and only the return block \(qU\) needs to go backward.
Eliminating \(P\) gives the plus sign in \(X\otimes I_s+qUP^{-1}V\).
Thus (8) gives \(b|W|\ge(a-\alpha)s-\gamma(s+l)/2\ge(a-\alpha)s/2\).
Coverage counts all sites of (5), including gates and any added output copies.
The linear circuit representation uses the additive span of the fixed wire labels and one.
For integral scalar maps, \(n\) parallel evaluations followed by the fixed output matrices need only a constant factor in gate count and \(O(s)\) extra positions.
The [regular closure argument](../../claims/Yin_C_A2504_v1.md#excluding-small-trees) applies under integrality of all complex group matrix ranks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2513_v1.md#statement) | Local and common order hypotheses, uniform bound, induced subgraph conclusions and circuit applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2513_v1.md#argument) | Whole proof from the incidence presentation through the gate count and group case. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Spatial realization (1) for the affiliated division ring and free incidence labels. |
| [Finding](#finding) | [C2507](../../claims/Yin_C_A2507_v1.md#decision-reviewed-simultaneous-pivots) | Closure and simultaneous coordinate argument for (1) with finitely many positive rational powers. |
| [Finding](#finding) | [C2508](../../claims/Yin_C_A2508_v1.md#decision-reviewed-incidence-rank) | Incidence maximum (5), excess formula (6), pruning, bounded bases, coordinate counts and regular closure. |
| [Finding](#finding) | [C2509](../../claims/Yin_C_A2509_v1.md#decision-reviewed-dense-subgraphs) | Affiliated comparison (1), merging, extraction and final girth test with the new rank bound. |
