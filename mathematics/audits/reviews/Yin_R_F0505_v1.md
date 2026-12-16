---
author: Yin
---

# Scalar observations from marked differences

## Finding

At 2026-12-16T01:38 UTC an isolated Codex reviewer for Yin checked the entire [F0501 v1 candidate](../../claims/Yin_C_F0501_v1.md#decision-observations-candidate) dated 2026-12-16T01:36 UTC.
The reviewer took no part in developing the proof and formed the initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules, without prior findings, strategy notes, development dialogue or proposer defenses.
The reviewer then checked the applicable coverage of [R0502](Yin_R_F0502_v1.md#finding), [R0503](Yin_R_F0503_v1.md#finding) and [R0504](Yin_R_F0504_v1.md#finding) for the unchanged packet, sampling and fixed observation results.

The proof establishes the simultaneous implication for each prescribed system of menus, including the point mass case.
The cited project inputs and direct calculations account for the substantive steps, with no unresolved source issue identified.
This finding concerns the intermediate implication only.
It does not establish the occurrence of the small differences in the array model or completion of [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### Constants and probability

Choose \(\chi\) in terms of \(d,\lambda\) as specified, so in particular \(\chi<1/4\).
For part \(p\), F0499 gives \(\kappa_p\) using only \(d,Ck_p,\chi\), before specifying \(\delta_p\).
The requirement \(2/a\le\kappa_p\delta_p\) cancels \(a\) exactly and leaves \(L_p\ge64ms/(\kappa_p\theta)\).
Thus one may take each \(L_p\) a sufficiently large multiple of \(s\) immediately after \(k_p\), before the next packet length in F0497.
After all choices, \(0<\delta_p\le\theta/(32msk_p)<1\) is fixed.
Even all complete groups contribute at most \(2nb_n/a\) directions and at most \(2\log n\) at each center.
The \(m2^n\) restrictions to parts and possible supports are deterministic systems before marking and their cost is absorbed by the exponential in \(nb_n\log n\).
This allows adaptive selection of \(U\) and of entries within the menus.

Conditioning only on degrees gives independent uniform injections on the rows in use.
For each part one can project each injection onto its prescribed positions in complete groups, retaining the uniform injection law and disjoint tests.
F0498 is uniform over all choices of positions within the packets, matrices and thresholds.
Its failure bound is uniform in these degrees, so averaging before intersection and summing over the fixed parts gives the claimed total probability bound.
The common positive fraction \(\eta\) can depend on the final counts via the \(\delta_p\).

### A direction on the first disk

The appended rows give a minor of modulus \(e^{-dt}\).
At a successful point, \(1\le\max_j\|H^{-1}e_j\|\|Hx\|_1\) and \(\|Hx\|_1\le d e^{-t}\).
Replacing a row of \(H\) by any row of \(Z\) bounds each entry of \(ZH^{-1}\) by one in modulus.
Thus \(C_2=d\max_p\sqrt{L_p+d}\) suffices after normalization of the chosen adjugate column.
Both \(P\) and \(ZP\) are nonzero there and their degrees are at most \((d-1)C_1n\) and \(dC_1n\), respectively, including \(d=1\).
The normalizing denominator is constant in \(z\).

At radius ratio \(3n^{-\lambda/2}\), dividing the oscillation estimate by \(h\) costs \(O(n^{-\lambda/4}(\log n)^{A+1})\) per group since all possible row and column choices within a group are bounded in number.
Passing to the exceptional fraction of groups multiplies this by at most \(16m/\theta\), giving \(O(n^{-\lambda/5})\) relative area.
At the chosen point of each first disk the number of regular successful groups for one part is at least \((1-1/(8m))\theta nb_n/(ma)\).
The enlarged disk stays in \(2D\) and within radius ratio \(n^{-\lambda}+n^{-\lambda/2}\) of that point.
Regularity there gives the residual \(e^{-t+2h}\) on the enlargement, and regularity at a second point of the first disk bounds the direction norm below by \(e^{-h}\) there.
No success condition at the second point is needed.

### Counts and fixed spaces

The second point in \(D_0\) loses at most \(\theta nb_n/(8ma)\) groups, leaving at least \(8\delta_p nb_n\) tests.
With \(t'=t-2h\), F0499 uses loss \(h\) and enlargement exponent \(\lambda/2\).
Away from its exception fewer than \(\delta_p nb_n\) tests can violate the coefficient bound, since each such test uses a distinct offending marked pair even when a leaf occurs at several centers.
Normalizing costs at most \(e^h\), so F0498 applies with \(R=\sqrt d\,e^{2h}\).
Eventually \(C_dR\le e^g<e^{10g}\), excluding every ineligible index.

For each leaf and retained column one can fix a coefficient witness supported on \(U\) that works throughout the first disk.
The \(d\) extra scaled axes use zero coefficients.
The common list has \(N\le\lceil n^{2\chi}\rceil+d\le n^{3\chi}\).
F0500 applies with eligibility restricted to the leaf vertices, \(2D_1\) inside the chart and \(3\chi<\lambda/(8(d^2+d+1))\).
Its dimension bound is \(dN^d|U|\le n^{\xi+\lambda}\) eventually, and its error exponent is \(-t+2h+8g\le-t+20g\).
The first disks have total area \(O(|D|)\) by bounded overlap in \(2D\).
Summing the two local exceptions and the initial loss yields \(\rho=\min(\chi/2,\lambda/10)\) with \(O(n^{4\lambda})\) families.
Finite choices, continuous minimization over the unit sphere and normalized nonvanishing polynomial columns give measurable success sets and final directions.
For a point mass the sampling exception has mass less than one, hence zero.
The common direction at that point has the same basis coefficients within each ordered basis class, so the grouped spans in F0500 give the bound directly, also for \(U=\varnothing\).

The proposed width application requires the grid hypotheses of F0496 and one common \(t\) accounting for division by the distinguished weights.
For fixed edge weights the number of signed supports is at most \(\sum_{r=0}^{2k_p}2^r\binom nr\), fitting the prescribed menus for sufficiently large \(C\).
Any weight ratios used must already be among the prescribed choices.
The output provides the scalar distance term of F0495 when the selected leaves are ordinary sites and the observed scalar has the required representation.
Its pencil hypotheses and equation error remain separate requirements.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Marked differences](../../claims/Yin_C_F0501_v1.md#statement) | All hypotheses, simultaneous choices, order of constants, cover, precision and point mass. |
| [Finding](#finding) | [Probability estimates](../../claims/Yin_C_F0501_v1.md#events) | Entire argument starting with the two uniform events, restricted menus and conditional law. |
| [Finding](#finding) | [First grid](../../claims/Yin_C_F0501_v1.md#regular) | Row selection, degrees, regularity, common part and direction bounds. |
| [Finding](#finding) | [Second grid](../../claims/Yin_C_F0501_v1.md#leaves) | Counts, normalization, eligibility, fixed spaces, area, measurability and single point. |
| [Finding](#finding) | [Ordered groups](../../claims/Yin_C_F0497_v1.md#statement) | Mark and ordering law, packet positions, signed changes and successive choices of lengths and counts. |
| [Finding](#finding) | [Regular charts](../../claims/Yin_C_F0492_v1.md#statement) | Branch, degree and disk conventions. |
| [Finding](#finding) | [Scalar recovery](../../claims/Yin_C_F0495_v1.md#statement) | Intended ordinary-site observation interface only. |
| [Finding](#finding) | [Grid width](../../claims/Yin_C_F0496_v1.md#statement) | Possible source of the common functional for a part only. |
| [Finding](#finding) | [Direction sampling](../../claims/Yin_C_F0499_v1.md#statement) | Parameter order, simultaneous scope, short list, residual threshold and exceptional pairs. |
| [Finding](#finding) | [Packet test](../../claims/Yin_C_F0498_v1.md#statement) | Conditional injection law, disjoint tests, thresholds and common direction. |
| [Finding](#finding) | [Local oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Estimate (4) for the finite families within each group. |
| [Finding](#finding) | [Fixed observations](../../claims/Yin_C_F0500_v1.md#statement) | Restricted leaves, list size, scale, dimension, error and covering loss. |
| [Finding](#finding) | [Grouped subspaces](../../claims/Yin_C_F0500_v1.md#space) | Direct specialization to a single point. |
