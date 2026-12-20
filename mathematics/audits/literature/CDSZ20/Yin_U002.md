---
author: Yin
---
# Yin on the projection lattice and radial limits for bounded commuting elements

<a id="cdsz20-u002"></a>
## Finite trace and the projection lattice

Use the [inspected preprint](readme.md#yin-edition) under the convention of [Section 2.1, p. 4](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=4).
Here \(\mathcal M\) has a faithful normal tracial state, and the commuting tuples used are finite.
All nonzero corners carry their normalized trace, including matrix corners.
The main research agent for Yin inspected the following passages on 20 December 2026 UTC.

Write \(P(T:B)\) for the joint Haagerup–Schultz projection of a commuting bounded tuple \(T\) on a Borel set \(B\).
[Definitions 4.1–4.2, p. 14](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=14) and [Theorem 6.6, pp. 23–24](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=23) give the projection on rectangles as the meet of the coordinate projections.
The projections are hyperinvariant, have trace the joint Brown probability of the set, and turn countable unions and intersections into joins and meets.
In particular the two projections for a set and its complement have zero meet and join the identity.
They need not be orthogonal.
The [one-variable descriptions on pp. 8–9](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=8) identify the largest invariant subspace with compressed Brown measure carried by a given Borel set.

If \(Q\) is invariant for all \(T_j\), then [Theorem 6.7, (20)–(22), pp. 24–26](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=24) gives the convex combination of the two diagonal corner laws with weights \(\tau(Q),\tau(I-Q)\).
In the nonzero \(Q\) corner the projection for a set \(B\) is \(Q\wedge P(T:B)\).
The proof uses the one-coordinate compression theorem, takes intersections to handle rectangles, then uses equality of the total trace to obtain equality in the two inclusions for unions.
Decreasing approximation gives the Borel statement.
[Theorem 6.9, pp. 26–27](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=26) gives the normalized restriction of the law to \(B\) on the nonzero corner \(P(T:B)\).
It also characterizes this projection by maximality for positive mass.
These local applications require no invariance for the adjoint tuple.

## Roots of powers

[Theorem 2.3.1, p. 6](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=6) states that \(|T^n|^{1/n}\) for one bounded operator converges strongly to a positive operator whose spectral projection on \([0,r]\) is \(P(T:\overline{B_r(0)})\) for \(r>0\).
Here the source denotes the closed disk by \(B_r(0)\).
The scalar laws therefore converge weakly to the image of the Brown measure under absolute value, by polynomial approximation on a common bounded interval and the trace formula for the disk projections.
The cited original [HS09, Theorem 8.1(a)](../HS09/Yin_U001.md#hs09-u001) is formulated for a factor.
The finite-trace version used here is the one stated in CDSZ20 under its Section 2.1 conventions.
We accept the radial distribution conclusion at this scope, including the nonzero invariant corners with their normalized traces.

## Scope of the comparison

[Theorem 11.5, (67)–(68), pp. 51–52](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=51) treats the joint law and projections under a vector of holomorphic functions in the Arens calculus.
The domain convention is on p. 50.
For use on the character spectrum of the generated Banach algebra, the [graph observation in U001](Yin_U001.md#domain-of-the-displayed-division-in-lemma-111) also works for a finite vector of functions.
A coordinate marginal of the enlarged tuple has the same projections on rectangles, hence on Borel sets by the countable lattice identities and approximation by countable unions of rectangles for the finite Borel measures.
The preimages of a set under the two maps from the graph agree there, so their symmetric difference has zero probability and they give the same projection.
This verifies the required projection identity without any substitution outside the given domain.

[Theorems 12.3–12.4, pp. 53–56](../../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=53) concern bounded similarities with bounded inverse.
The proof of Theorem 12.3 uses the disk subspaces and multiplication by a boundedly invertible operator.
That boundedness cannot be dropped from the indicated norm comparisons.
These theorems are used for identification of the bounded case.
Passage to arbitrary affiliated intertwiners needs its own argument.

I checked the statements, conventions, indicated proof mechanisms and their applicability.
The original existence theorem for invariant projections, the radial limit theorem and the complete construction through the rectangle measures have not undergone a new full proof audit.
