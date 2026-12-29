---
author: Yin
---

# Independent review of classical couplings for ordered products

## Finding

At 2026-12-29T22:52 UTC I independently checked the full statement and argument in [C2474 v1, initial decision](../../claims/Yin_C_A2474_v1.md#decision-initial) for Yin.
I worked in a separate agent context outside proof development, with the fixed proposal, its required inputs and the governing instructions.
I received no development discussion, author defense or earlier review conclusions.
The proof passes at the stated scope.
I checked the cited results at their interfaces, without a new audit of their entire proofs or of the surrounding Task.

### Rank and attainment

Matrix centering over the numerical base centers each entry, so the two Gram matrices meet the rectangular freeness hypothesis in C2471.
The summed matrix trace gives each nonzero scalar row or column rank one in its fiber.
Each cost in (5) is therefore the sum of the marginal masses outside the respective sides of a zero rectangle.
Conversely, spanning the columns of any zero rectangle recovers a cut costing at most the corresponding sum.
Splitting the middle identity gives the same upper bound without freeness.

After deleting zero vectors, a proper minimizing space splits the problem into two smaller widths with disjoint marginal sets.
For cuts inside the space the omitted cost is exactly \(\nu(Y_1)\), and for cuts containing it the omitted cost is \(\mu(X_1)\).
The induced minima therefore add to the desired mass, including when one is zero.
Without such a space, violating direction rectangles must have both sides nonempty since the threshold is \(\max(m,l)\).
Compact limits of their closures have combined mass at least this threshold by containment in shrinking neighborhoods.
Their pairings vanish, so the limiting columns span a nonzero space annihilated by a unit row.
Its cut would attain the minimum, proving the required uniform separation even for unequal masses.
Every cut avoiding the large middle arcs now costs at least \(r_0\) by the bound on unjoined cells.
Positive flows use only positive-mass cells, so the normalized products have finite weights.
The residual marginals have piecewise constant densities on finite refinements, and any additional mass on \(f\ne0\) would violate the cut bound.
This proves the claimed bounded density.

### Leading logarithms

Partial measures complete by the residual product, while a fraction of a threshold level realizes the best mass \(s\) in any joint law.
The decreasing continuous truncations give the claimed maximum even at negative infinity by compactness and comparison at each fixed truncation.
In C2469 (8) the sink term is \(-s\theta\).
The three positive parts for a cell pair dominate the sum of their arguments, \(c'_{ij}+\theta\).
Charging the middle terms to row masses at most one can only reduce the dual cost.
Together with the lift of cell masses and uniform approximation, this proves (6).

Right multiplication represents the second abelian algebra and commutes with the left action.
The joint law at the unit vector has the two given marginals and evaluates the squared norm of the scaled product.
The majorant bounds its integrand by the indicator of the nonzero set, whose mass is at most \(r\).
Jensen's inequality on mass \(s\) gives the term \(s\log(r/s)/2\), and C565 (8) applies to bounded expansion factors even for a singular product.
For the reverse estimate, Cauchy–Schwarz bounds the reward by the sum of the logarithms of the two scaled norms.
Each partial marginal selects mass \(s\), so its integral of the respective logarithm cannot exceed the corresponding leading integral.
Taking the metric infimum in C2471 with two factors and middle trace \(d\) gives exactly the loss \(d h(s/d)/2\).
The cut bound forces negative infinity above rank.
At rank the upper error vanishes.
If \(W_r\) is finite, completing its maximizing measure leaves all residual mass on the zero set.
If \(W_r=-\infty\), the rank maximizer already attains the upper bound.
At zero rank all empty integrals vanish.
The entropy loss is uniformly bounded for bounded width, and the bounded density transfers integrability on the nonzero set.

### Examples and applications

The matching atoms give orthogonal input and output supports, so C691 as applied in C2471 contributes \(-h(s/d)/2\) per pair, including the endpoint by continuity or direct evaluation.
For the fair bits the centered fourth moment gives \(\mathrm t(qpqp)=3/16\), hence a nonzero off-diagonal corner despite mean square one.
The Fourier phases give one singular value \(\sqrt N\) of trace mass \(1/N\).
In the converse example each consecutive ordered pair contributes at least \(1/8\), whereas exchanging the two half masses keeps the difference away from zero.

The group traces give product and free laws in the respective products.
Factoring the shifted coefficient matrix preserves monomial order for each \(\lambda\), with \(P-\lambda\equiv0\) handled directly.
Right multiplication by \(u^*\) preserves rank, so C2470 (3) applies to the single repeated lamp for torsion-free \(G\) and \(d\le3\).
This use yields no free lower estimate for the lamp or assertion about Brown atoms.

### Source scope

I checked the published ACSY24 comparison on pp. 3 and 51–52 and used the cited source notes for AJ23 and Gale.
The atom comparison and matrix limit, the scalar entropy penalty and the directed cut attribution match the uses here.
The finite flow and reward arguments are supplied directly in C2469.
I found no missing source input at this scope and did not audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2474 statement](../../claims/Yin_C_A2474_v1.md#statement) | All hypotheses and conclusions, including attainment, errors, limiting cases and applications. |
| [Finding](#finding) | [C2474 argument](../../claims/Yin_C_A2474_v1.md#argument) | Whole argument from subspace cuts to the repeated lamp, with examples and dependency uses. |
| [Finding](#finding) | [C2471](../../claims/Yin_C_A2471_v1.md#decision-reviewed-free-products) | Rectangular (1) and (3), equal-trace free pair and group inclusions in the free product. |
| [Finding](#finding) | [C2469](../../claims/Yin_C_A2469_v1.md#duality-on-the-graph) | Real capacities, directed cuts and dual (8) for linear cell rewards. |
| [Finding](#finding) | [C565](../../claims/Yin_C_A0565_v1.md#singular-values-and-brown-projections) | Product inequality (8) for bounded operators including zero determinants. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#projections) | Scalar projection formulas (1)–(3) applied at trace \(s/d\). |
| [Finding](#finding) | [C2470](../../claims/Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Formula (3) with one origin lamp in widths one through three. |
| [Finding](#finding) | [ACSY24](../../literature/pdf/ACSY24.pdf#page=3) | Theorem 1.1 and Proposition 5.4 as comparisons only. |
| [Finding](#finding) | [AJ23](../literature/AJ23/readme.md#yin) | Theorem 1.1 (1.8) at the exterior real argument, from the v4 note. |
| [Finding](#finding) | [Gale](../literature/Gal57/readme.md#yin) | Minimum Cut Theorem, pp. 1076–1077, via the directed-flow note. |
