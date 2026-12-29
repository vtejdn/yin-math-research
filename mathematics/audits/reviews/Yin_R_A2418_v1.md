---
author: Yin
---

# Independent review of the stationary determinant comparison and finite cycle approximation

## Finding

On 2026-12-29T20:37 UTC I found the full argument of [C2447](../../claims/Yin_C_A2447_v1.md#statement) sound through its [initial decision](../../claims/Yin_C_A2447_v1.md#decision-initial), Git blob `e15bf1bc6bd49d193d6cd8b264e5306b84a00a96`.
I was an isolated reviewing agent with no role in developing the proof.
I read the proposal, then the relevant arguments of C512 and the A0006 contract, without proposer discussions, defenses or prior review findings.
The assertion is existence of a common law for all tests, with no uniqueness requirement.

### The law, the matching and deletion

For each fixed test the sum of the coefficient norms bounds every retained operator norm.
Polynomial approximation therefore gives continuity of the expected logarithm from finite diagonal walks.
Even the intersection over all sizes, coefficients and positive parameters is closed, and the full graph with the lifted type matching belongs to it.
The edge count is continuous on the compact space of stationary graph and fractional matching laws.

For fixed \(j\), bounded degree gives each available short augmenting path a uniformly positive conditional probability of selection.
Each selection adds a matched row and the expected matched count is bounded by \(k\).
For every \(\eta>0\) some finite round therefore has expected count at most \(\eta\) of available paths starting at identity rows.
Counting these paths by their ends bounds the unmatched neighbors at each of the first \(j\) reachability steps.
The fractional perfect matching sends the full mass of the reached rows to their neighbors, so adjoining the original unmatched rows gives growth at least \(u-\eta\) per step.
The bound \(u\le\eta+k/j\), equality of the two matched counts and closed local constraints give a perfect matching in a joint limit with the original graph marginal.

Translation interchanges the two ends in the trace of a product, including all matrix coordinates.
For fixed \(t\), the mixed derivative of the logarithmic trace in C512 is nonnegative with \(W=\sqrt t A_z\) by trace cyclicity and positivity of both resolvents.
The phases on a closed walk are scalars, so they cancel without reordering matrices.
Uniform bounds on \(b^j e^{-c b}\) for \(c>0\) justify norm differentiation inside the half-plane.
The resulting bounded convex function of the real part is nonincreasing, and bounded convergence of moments gives both endpoint traces.
Deletion thus works for every test of the same law.

Fix any jointly stationary perfect matching.
After a proposed finite cut is removed, the union of components meeting its sources separates them from all its targets exactly when the stated path test holds.
The matching stays within the sides, even if both are infinite.
For a prescribed edge set \(B\), freeness on edges bounds the number of its translates containing any given edge by \(|B|\).
The resulting stationary sum of cut gradients vanishes on the matching, so positive probability of that cut would allow deletion below the minimum.
Countability excludes all such cuts, including every singleton arising from an unmatched bridge.

### Potentials and conditional estimates

The optimization in (4) takes place in finite sums of \(L^2\) on the given marked space, with the other sites defined by shifts.
Setting fields to zero off \(D\) is a closed linear constraint.
In C512's separation argument only deficits on \(D\) enter the box supremum, and adding those deficits at their rows gives feasible potentials.
The local positive maxima give square integrable bounds for clipping, so weak compactness gives attainment on that same space.
Complementary slackness supports \(h\) on the zero graph, and comparison with the fractional perfect matching gives (4).
Any subsequence losing a fixed positive edge count would have a stationary limit point satisfying every test with a smaller count.
The vanishing expected vertex deficits make the limiting fractional matching perfect.
This proves (5) without a uniform bound on the potentials.

Path integration identifies the orthogonal complement in (2) with harmonic differences.
The finite vertex and cycle equations give a measurable covariant projection, extended by zero on absent edges.
On a finite set the internal differences depend linearly on at most one boundary value per crossing edge by the maximum principle.
Components without boundary contribute zero.
The internal compression has trace at most its rank, giving (6) after counting internal edges twice.

In (7) the fields are jointly stationary with the base and the added site marks.
The product basis is permuted under shifts, and conditional centering eliminates its empty support.
Splitting squared coefficients over their supports preserves their total mass.
The reverse triangle inequality on each site's coefficient list followed by Cauchy–Schwarz bounds the sum of absolute mass differences by twice the conditional \(L^2\) distance.
Translation and Tonelli give expected mass at the identity at most \(2k\), hence finite positive superlevel sets almost surely.
Integrating (6) over their levels and translating back gives (7) with \(C=6\sqrt N\) for \(N\) listed terms.

### Gaussian fields and spectral limits

Each row of \(P\) has squared norm \(P_{ee}\), so the Gaussian series converges in conditional and joint \(L^2\).
Uniqueness of the limit gives covariance under shifts.
The projection kills the coefficient vector of each divergence or cycle equation, so all these equations hold simultaneously by countability.
The potentials in (5) are measurable functions of the base and the Gaussian tuples.
Applying the same functions to independent tuples over that base makes the clipped difference conditionally centered.

Write \(\delta_T=o(1)\) for the exceptional edge count and \(p=\langle P_{ee}\rangle_E\).
The clipped gradient has energy at most \(2p/R^2+4\delta_T\), giving (8).
Stationary summation by parts gives \(\langle Z\,d(RF_{T,R})\rangle_E=0\).
On good edges monotonicity makes the integrand nonnegative, with equality to \(Z^2\) when both endpoints are unclipped.
The exceptional contribution is bounded by \(2R\sqrt{2p\delta_T}\), while the missing exceptional square mass tends to zero by the fourth moment.
Conditionally \(Z_e\) has variance \(2P_{ee}\), so the expected sum of \(Z_e^4/P_{ee}\) is \(12p\) with the stated zero convention.
The endpoint estimate therefore bounds the upper limit of the \(Z^2\) mass lost to clipping by \(\sqrt{12pC'/R}\).
Taking \(T\) to infinity first forces \(2p\le\sqrt{12pC'/R}\) for every \(R\).
Thus \(p=0\), and stationarity and countability annihilate every projection column almost surely.

Dividing by \(\log t\) gives the positive spectral mass by bounded convergence.
Subtracting \(kl\log t\) leaves the integral of \(\log(s^2+1/t)\) over singular values, decreasing from a bounded upper envelope for \(t\ge1\).
At equal ranks the same calculation on the positive spectra gives the omitted-zero comparison, allowing infinite negative limits.
A scalar matching with nonzero coefficients has full rank and finite logarithm.
Its expected frequencies decompose into perfect type matchings, giving (3) and injectivity by faithfulness.
The bridge conclusion covers forests.
This review establishes the reduction only and gives no general finiteness conclusion for cyclic retained graphs or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2447_v1.md#statement) | Common law for all matrix tests, cycle closure, cuts for each jointly stationary matching, ranks and both logarithmic comparisons including (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2447_v1.md#argument) | Whole argument from minimization through (4)–(8), the Gaussian and spectral limits and the matching case. |
| [Finding](#finding) | [C512 decision](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | The four arguments below as applied to stationary random subgraphs, without invoking the separating weight or lamp conclusions. |
| [Finding](#finding) | [C512 potentials](../../claims/Yin_C_A0512_v1.md#stationary-fractional-matchings-and-potentials) | Stationary shifts, separation, attainment, slackness and matching size on the given marked space. |
| [Finding](#finding) | [C512 augmenting paths](../../claims/Yin_C_A0512_v1.md#an-ordinary-matching-up-to-arbitrarily-small-loss) | Finite-round priority selection and endpoint counts for bounded-degree stationary graphs. |
| [Finding](#finding) | [C512 phase comparison](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Covariant trace, mixed derivative, analytic estimates and cancellation for the half-plane deformation. |
| [Finding](#finding) | [C512 finite matching facts](../../claims/Yin_C_A0512_v1.md#two-finite-matching-facts) | Convex decomposition of fractional perfect matchings on the finite type multigraph. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace and omitted-zero convention only. |
