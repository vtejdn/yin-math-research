---
author: Yin
---

# Independent review of directional marks and phase recovery

## Finding

At 2026-12-15T20:33 UTC a separate Codex reviewer for Yin checked the full [directional marks argument](../../claims/Yin_C_F0441_v1.md#sampling) and both statements in the revision dated 2026-12-15T20:31 UTC.
The reviewer had no part in developing the proof and formed the findings from the candidate, the specified mathematical inputs and the applicable rules, without prior reviews, development discussion or proposer explanations.
The argument establishes (1)–(4) at the stated scope, including the pathwise implication on subsequences.

### Sampling and independence

At each fixed cutoff the averaged tail tends to zero for each of finitely many colors.
Choose cutoffs decreasing slowly enough that the maximum of these averages still tends to zero.
Discarding pairs whose normalized tail in any color exceeds the square root of this maximum loses \(o(n^2)\) pairs.
On \(|Y-Y'|>2u_n\) the squared difference costs at most four times the squared modulus of the larger copy, itself above the cutoff.
This gives the uniform upper tail in (5), while the lower tail costs at most \(n^{-2}\).
In particular \(nL\ge1\) eventually, so even \(b_n=\min(\log n,1/(4u_n^2))\) works for large \(n\).

The endpoint marginal is dominated by \(4u_n^2\mu/L\), making the complementary law positive.
For every selected color the mixture restores the same joint product of original laws across colors.
Eligibility depends only on candidate data, so revealing the ineligible marks leaves independent Bernoulli choices on eligible pairs.
Diagonal data can be sampled independently.
The endpoint separation excludes simultaneous membership in a disk of radius \(1/(3n)\).
Independence of \(Y^0\) and the fair endpoint then gives separation probability at least \(1/2\), with both upper cutoff losses \(o(1)\) by domination and \(\mu\{|Y|>n^2\}\le n^{-5}\).

An overlapping cut gives each independent unordered indicator weight at most two.
Dividing the weights by two bounds each exponential moment by that of a Bernoulli variable of equal mean by convexity.
The ordered eligible mean is at least \((0.49-o(1))|I||J|\) for each fixed size threshold, and the marked mean is this mean times \(b_n/n\).
Thus the fixed gaps to \(0.4\) and \(0.3\) give exponents of order at least \(n^2\) and \(b_n n\), respectively.
The total and incident means are at most \(b_n n\) and \(2\lambda b_n n\), giving the same marked exponent for their upper deviations at fixed \(\lambda\).
These bounds absorb all \(4^n\) choices.

### Direction test

The squared weight cancels the denominator in the expectation for the real-linear map \(T\).
Independence and centering double the original second moment of \(T(Y)\), with uniform truncation error \(o(1/n)\) since \(\|T\|\le2\).
The resulting bounded ratio gives a fixed positive chance of a favorable direction.
The excluded probabilities are bounded by \(c_2^2/(nL)\), \(4/(nLC^2)\) and \(2/C^2\), using independence of the two original copies before weighting for the middle estimate.
On the remaining favorable event at least one endpoint difference from \(Y^0\) has relative discrepancy at least \(c_1/(2+4C/c_2)\) and modulus at least \(c_1c_2/(4\sqrt n)\).
The endpoint bounds ensure eligibility for that choice, and the independent coin retains at least half this probability.

Both orientations carry the same coefficient \(c_\beta\), so the tested relative discrepancy cancels its modulus even for nonreal active coefficients.
Centering across independent colors removes cross terms in (1), and counting both orientations gives the factor \(2/n^2\) with the normalized second moments.
At energy at least \(\lambda/2\), the upper bound four forces a positive fraction of retained pairs with a qualifying color at threshold \(\lambda/4\).
The color choice costs at most a factor \(g\).
Independent marking thus supplies the lower count with failure exponentially small in \(b_n n\).
The energy and relative discrepancy have respective Lipschitz bounds eight and two in the maximum phase distance.
A fixed mesh for each \(\lambda\) preserves both margins, and \(b_n\to\infty\) absorbs its exponential number of phase assignments.
This proves simultaneous validity even for phases selected from the data.

### Ratios and scope

Summable failures for each rational threshold give the common eventual properties under any cross-size coupling.
Taking arbitrarily small fixed thresholds in the incident estimate shows that arbitrary assignments on \(o(n)\) sites cost only \(o(b_n n)\) edges.
Equal moduli in opposite orientations force the endpoint modulus ratio to approach one on all remaining good edges.
A positive fraction separated from a median by any fixed relative tolerance would contradict the marked cut bound to the opposite median half.
This also covers ties and leaves a positive normalization for every \(n\).

For \(a=R_l d_{li}/(R_i d_{il})\), the relative phase discrepancy satisfies \(\left|1+\frac{a}{|a|}\right|\le2|1+a|\).
Hence (3) forces vanishing energy for the normalized phases and for any deterministic minimizer.
Holding these phases fixed in the original laws, the identity for \(h_l-h_i\) uses exactly the second moment \(1/n\) and the unit sum of squared coefficients.
The resulting mean squared difference tends to zero.
A row with at most the mean error gives a common phase outside \(o(n)\) sites, yielding (4) after division by the median.

The [one-change test](../../claims/Yin_C_F0440_v1.md#statement) concerns a particular block of positions.
Removing a mark reverses both increments, leaving their ratio unchanged.
Obtaining consistent ratios on all but \(o(b_n n)\) ordered marks remains a separate hypothesis here.
This review makes no first-index or Task completion finding.

### Sources

The earlier construction supplies the mixture method and the graph argument supplies the weighted indicator estimate.
The changes and bounds above were checked directly.
The cancellation test supplies application context only.
No unresolved source dependency or attribution issue was found for these steps.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Directional marks](../../claims/Yin_C_F0441_v1.md#statement) | Full representation, graph estimates and uniform phase implication (1)–(3). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0441_v1.md#sampling) | Complete argument from (5) through the two subsequent proof sections, including conditional independence and graph bounds. |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_F0441_v1.md#ratios) | Full pathwise statement (4), arbitrary coupling, subsequences and exceptional sets. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0441_v1.md#directions) | Squared weighting, fair endpoint, color averaging and simultaneous phase test. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0441_v1.md#comparison) | Median normalization and agreement with a deterministic minimizer. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, centered variances and averaged off-diagonal Lindeberg condition. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the linear combination and cross-size coupling question. |
| [Finding](#finding) | [Cancellation test](../../claims/Yin_C_F0440_v1.md#statement) | Orientation and scope of the one-change application only. |
| [Finding](#finding) | [Earlier candidates](../../claims/Yin_C_F0433_v1.md#inputs) | Truncated differences, product mixture and exposure of eligible marks. |
| [Finding](#finding) | [Graph bounds](../../claims/Yin_C_F0430_v1.md#graphs) | Weighted independent indicator estimates for ordered cuts and incidence. |
