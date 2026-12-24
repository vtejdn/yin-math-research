---
author: Yin
---
# Independent review of typical integer minors and their common divisor

## Finding

At 2026-12-24T12:03 UTC I independently inspected the full statement and argument of [C1648 v1 through its initial decision](../../claims/Yin_C_A1648_v1.md#decision-initial) of 2026-12-24T12:01 UTC for Yin.
I worked in isolation, took no part in proof development and received the fixed proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on this submission.
The proof establishes (1)–(5) and the endpoint criterion under the stated assumptions.
No mathematical correction is required.

### Local models and entropy

In the permutation example, the finite tests of products and equalities must distinguish unequal endpoints as well as identify equal ones.
Tracing the walks through one more step includes every incidence needed for the ball and combines coefficients before zero edges are discarded.
For general models, the bounded row and column sums give a uniform norm bound \(C\).
The Gram moments are weighted closed walk counts, with the exceptional roots contributing \(o(1)\) after division by \(N\).
The input singular measure then has mass \(n\), and continuous functions on the common compact interval give the asserted fixed parameter limits.
For integral \(T_N\) the leading coefficient in C1647 is a positive integer, so for \(0<t<1\) the count of singular values in \((0,t]\) times \(\log(1/t)\) is at most \(nN\log C\).
Convergence of the mass above \(t\) at continuity points followed by \(t\downarrow0\) gives the rank limit, including zero.

At fixed tilt the graph projection formula in C1633 uses a continuous inverse multiplier on the bounded Gram spectrum.
The polynomial substitutes have finite propagation, so enlarged balls determine their entries on the test ball.
The finite pattern determinants of C1631 give uniform control of the probability errors since the number of sites in that ball is bounded.
Summing over the markings representing the same rooted pattern also handles ball automorphisms.
In each moment of \(Z^*Z\), replacing the projection by a polynomial costs a uniformly small error in operator norm for every marking.
The resulting root diagonals are bounded local functions of the marked graph, so their expected sums converge in the indicated normalization.

The sample used for \(Z\) includes the complementary input bits, and reversing them preserves the entropy given the past.
The independent priorities leave the determinantal law unchanged.
On the trivial group the finite chain rule gives the whole Shannon entropy.
In C1631 (2) the trace of the logarithmic correction carries a factor \(1/2\) for the passage from \(|Z|^2\) to \(|Z|\).
Thus both normalized trace errors are at most \((m+n)\operatorname{arsinh}s\), which justifies taking the limit in \(N\) first at fixed \(s>0\) and then removing the regularization.

### Conditioning on the size

Write \(M=(m+n)N\).
For positive rank, C1647 gives \(|d_N(x_N)-k/N|=O(M^{3/4}/N)\) and the exact law \(\nu_{N,k}\) on the modal event.
In C1642 the finite dimensions are \(Nd_N(x_N)\) and \(Nd_N(x)\).
Dividing the expected disagreements and entropy bound by \(N\) gives exactly the factors in the proposal.
A disagreement affects only boundedly many roots of a fixed radius, and stationarity bounds the analogous limiting probability by summing disagreement probabilities over the ball.
Sending \(d(x)\) to \(u\) after taking the upper limit therefore works even when the modal parameters approach an infinite endpoint.
For \(r=0\) every fixed limiting dimension is already zero, and any zero finite matrix has the deterministic empty pair.

Revealing the graph sample before reversing the input bits preserves the Hamming distance used for the count estimate.
When both branches have positive probability, they have one disagreement at the revealed site and at most one more in expectation by C1647.
Thus each increment of the count martingale is bounded by \(2C_0\), giving variance at most \(4C_0^2M\).
The probability of a fixed positive deviation of the fraction from its unconditioned mean is \(O(N^{-1})\).
Division by the modal probability, bounded below by \(c/\sqrt M\), still gives \(O(N^{-1/2})\).
The information error in C1647 (4) divided by \(N\) tends to zero in mean absolute value.
The conditional information is \(\log Z_{N,k}-2\log V_{N,k}\), giving both assertions of (1) with the stated sign and factor.

### Coefficients and the endpoint

Positivity of the generating polynomial coefficients gives the upper bound at every fixed tilt.
At zero, \(Z_{N,k}\ge1\) suffices even for sublinear positive sizes.
In the interior, fixed parameters on either side of the inverse image of \(u\) eventually bracket every chosen modal parameter by monotonicity.
The \(n\)-Lipschitz bound and the modal log probability error \(O(\log N/N)\) then give the matching coefficient limit.
Taking expectations in (1) and using \(\log V_{N,k}\ge\log D_{N,k}\ge0\) proves (3).
In particular \(L(r)\ge h(r)\), excluding negative infinity before the continuity argument.
C1633 gives \(L(r)=2\mathcal P(T)\) and additivity for the independent support samples.
Both support traces equal \(r\) by polar decomposition, so averaging C1646 (1) gives the stated torsion-free bound, also at integral trace.
That entropy inequality requires no cutting hypothesis.

For \(r>0\) each fixed interior dimension gives eventual admissibility of its rounded sizes and eventual control of both errors in (2).
Taking increasing thresholds with errors tending to zero and using continuity from C1642 proves the simultaneous diagonal assertion.
For \(r=0\) the empty minor attains both values.
This sequence forces \(J(r)=0\) under the universal sublinear expectation hypothesis.
Conversely \(J(r)=0\) forces the nonnegative normalized log determinant to tend to zero in mean by (1) and the coefficient bound, and then (1) gives the coefficient limit for every sequence tending to rank.
At maximal size the leading coefficient is the square of the positive singular product.
The bound on all minors of one approximation implies the universal expectation hypothesis there, and \(J(r)\) is intrinsic to \(T\), so the transfer to any other stated approximation follows.

### Sources and limits

I checked [Mészáros, second preprint version](../literature/Mes20b/readme.md#unaudited-discovery-overview), §2.7, pp. 8–9.
Theorems 2.4 and 2.5 concern entropy limits for converging finite projection models under a projection limit or tightness, respectively.
They serve as a comparison only.
The proposal proves the entropy limit and the additional conditioning step locally.
I found no missing substantive source at the checked uses.
I used the five established project results below with their selected reviews at the indicated interfaces.
This finding covers C1648 alone and does not repeat those full proof reviews or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1648_v1.md#statement) | All local models including the permutation example, every admissible size sequence, (1)–(4), diagonal attainment, torsion-free bound and universal endpoint criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1648_v1.md#argument) | Whole proof including the rank limit, fixed tilt entropy (5), changing tilt, conditional concentration, coefficient bounds and arithmetic consequences. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite patterns, equality for the conditional determinantal entropy and normalized trace regularization. |
| [Finding](#finding) | [C1633](../../claims/Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph projection, variational identity, dimension range and independent support laws with their endpoint value. |
| [Finding](#finding) | [C1642](../../claims/Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Coupled optimal pairs in finite and stationary settings, total disagreements, entropy modulus and endpoint continuity. |
| [Finding](#finding) | [C1646](../../claims/Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Inequality (1) for the two support projections on a torsion-free group. |
| [Finding](#finding) | [C1647](../../claims/Yin_C_A1647_v1.md#decision-reviewed-information-concentration) | Conditional bit coupling, modal tilts, mode mass and mean, information error, graph law and coefficient polynomial. |
| [Finding](#finding) | [Mészáros](../literature/Mes20b/readme.md#unaudited-discovery-overview) | Second preprint version, §2.7, Theorems 2.4 and 2.5, comparison of entropy limits only. |
