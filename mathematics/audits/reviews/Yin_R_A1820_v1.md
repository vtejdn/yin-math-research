---
author: Yin
---

# The logarithmic moment threshold for five comparable terms per level

## Finding

At 2026-12-25T04:03 UTC I found the full statement of [C1857](../../claims/Yin_C_A1857_v1.md#decision-initial) proved by the submitted argument.
The proof uses the lower bound on relative coefficient moduli only for a weight with five surviving terms.
The estimates are uniform in the relative scales of the two weights.

I reviewed the proposal in an isolated agent context with no role in its development.
I read C1857 and C1856 through their initial decisions, then checked the mathematical inputs at the uses below.
I had no proposer discussion, defense or earlier review of this submission.
I checked the proof of the five-phase estimates directly and used the earlier established results at their cited scopes.
This finding concerns the claim and its dependencies at those interfaces only.

### Fourier estimates

In C1856 the collision probability of each pair of phases is bounded by the four-phase estimate with both radii repeated.
The bounded number of partner cells and Cauchy–Schwarz therefore give \(O_\kappa(s^2L)\), even after an arbitrary translation by the fifth term.
For the separate maxima, the three successive congruence moduli multiply to the normalized speed span \(H\).
The resulting count \(O(W^2(1+W/H))\) applies before taking each supremum.
At \(M=1/s\le H\), the sixth derivative estimate absorbs the square root of the dyadic count \(O(D^3 M^2)\).

For \(M>H\), the large derivative part has measure \(O(1/H)\) on each circle by monotonicity intervals.
The same bound for the innermost angular cutoff when \(\delta=H/M<1/H\) follows because three distinct speeds force two different speeds into one of two clusters modulo sign.
In both cases variation \(O(H)\) gives a bounded squared sum by splitting at \(H^2\).
On each angular difference with \(e\le E\le4e\) the Jacobian minor for the projection onto \(z_j\) has modulus \(a_0a_1a_j\Delta_{j0}\Delta_{j1}\).
Thus some coordinate minor is bounded below by \(c_\kappa e h\).
Eliminating \(Z_1\) gives at most eight regular solutions away from the zero denominator and at most four on it.
An identically vanishing equation off the exception gives a curve and hence no regular points there.
The two remaining phases cost \(O(h)\), cancelling the loss \(1/h\) before summing the dyadic ranges.
On each signed assignment the two group vectors control the first derivative, and \(eM\ge\max(H,M/H)\) covers both the other cutoffs and the higher derivatives.
The squared bound per piece is consequently \(O_\kappa(s^2(\delta/e)L\,eM^3/H)=O_\kappa(L)\).
For the initial piece when \(e=\delta\ge1/H\), the independent phase probability gives the required support bound directly.
Summing norms over \(O(L)\) pieces gives the required squared bound \(O_\kappa(L^3)\).

### Orbits and scales

For up to four terms C1855 applies directly.
For five terms the centered periodic and nonpolynomial contributions are summable since the dyadic costs are \(O(\sqrt n\,M^{-1/2}L(M)^{3/2})\).
In degree at least two the orbit vectors at any three distinct steps in one residue are independent, settling rank below three.
At higher rank the constant binomial coordinate leaves three free integers in a formal pair sum.
The first two powers determine the unordered steps, and three independent labels leave at most one free coordinate in the first preimage.
The second preimage is then fixed, giving \(O(M^4)\) ordered pairs per residue even at rank three.
In degree one and projected rank at least two, each of the boundedly many periodic image points leaves at most two free integers.
Thus the square root of the formal count costs \(O(D/s)\) on each shell in (5), including collisions.
The fourth derivative decay also makes the Fourier series absolutely summable for each fixed scale before specialization.

Projected rank zero contributes no degree one frequencies.
At rank one purity excludes them unless the generator lift belongs to \(P_1\).
With two speeds the periodic polynomials use at most five terms in total and the nonzero speed \(d\) gives \(da\in P_1\setminus K\).
With more speeds the lift has uniform phase independent of the periodic labels.
The latter may be mutually dependent because C1856 takes each supremum separately.
The nonzero cosets give exactly the required projections, so four generators in C1854 give the factor \(L(n)^{3/2}\) in norm.

The actual sublevel bound gives cutoff norm \(O(s^{1/8})\), hence error \(O(\sqrt n)\) after summation below \(n^{-4}\).
Above one the coefficients divided by the scale still have moduli at least \(\kappa/5\).
The largest cost of integration is \(O_\kappa(\sqrt n\,L(n)^{3/2+5/2})\), including \(n=1\).

### Consequences

Division by \(5b\) gives a uniform exponential logarithmic tail for the larger weight, which can go first by reversing the shift.
Both logarithms are square integrable and their additive constants cancel under centering.
The variance bound \(O_\kappa(nL(n)^8)\) gives the powers \(-2\) and \(10\) in (1) by C1789, including zero in the spectral interval.
The tail tends to zero and gives uniform integrability at each order below two by using a larger order below two.
The [endpoint example](../../claims/Yin_C_A1206_v1.md#three-asymptotics) at \(M=1\) has weights \(1\) and \(1-a^{-1}b\), so its positive \(t^{-2}\) asymptotic applies for every \(\kappa\).

In (3) the invariant maximum costs at most the sum of the two mean absolute errors on replacement by block averages.
Length-two tests give common collection and normalizations.
The [common approximation](../../claims/Yin_C_A1798_v1.md#statement) at \(M\) of order \(\sqrt{R/L(R)}\) gives error \(O(L(M)^2/M)\).
Keeping the difference of the two normalization constants exact in the absolute value integral makes the Taylor error uniform in that difference.
With degree \(K=O(M L(M))\), a sufficiently small proportionality constant in \(M\) gives \(2MK+2\lfloor R/8\rfloor\le R\) by ordered transport.
The resulting \(O(R^{-1/2}L(R)^{5/2})\) fits within the block error.
A single weight uses the sublevel bound and the mean log approximation alone.
For bounded \(R\) the larger weight gives a uniform lower bound after normalization by \(b\), and the operator norm gives the upper bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1857 statement](../../claims/Yin_C_A1857_v1.md#statement) | All hypotheses, estimates (1)–(3), injectivity, uniform integrability and divergence at two. |
| [Finding](#finding) | [C1857 argument](../../claims/Yin_C_A1857_v1.md#argument) | Whole proof including multiplicities, projected rank alternatives, cutoff integration and both transfers. |
| [Finding](#finding) | [C1856 initial](../../claims/Yin_C_A1856_v1.md#decision-initial) | Proof of the independent phase probability and separate maxima at all scales and speeds used here. |
| [Finding](#finding) | [C1854](../../claims/Yin_C_A1854_v1.md#decision-reviewed-periodic-coefficients) | Purity, periodic coefficients and binomial estimate with four generators. |
| [Finding](#finding) | [C1855](../../claims/Yin_C_A1855_v1.md#decision-reviewed-four-per-level) | Four-term case, phase estimate, orbit separation, formal shells and endpoint example. |
| [Finding](#finding) | [C1826](../../claims/Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | Orbit classifications, residues, binomial coordinates and periodic image count. |
| [Finding](#finding) | [C1801](../../claims/Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Estimate (5) with four differences and the finite block comparison with five terms. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate, centered orbit inequality and stationary representation. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula, shift reversal and (3) at variance exponent one and logarithmic power eight. |
