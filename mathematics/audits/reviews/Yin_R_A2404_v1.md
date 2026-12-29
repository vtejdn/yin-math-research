---
author: Yin
---

# Independent review of the determinant sign through five coordinates for any number of factors

## Finding

At 2026-12-29T19:58 UTC I found both assertions of [C2433 v1](../../claims/Yin_C_A2433_v1.md#statement) proved under the stated factor hypotheses.
I reviewed the entire argument through the [initial decision](../../claims/Yin_C_A2433_v1.md#decision-initial), Git blob `699dbeb2ef7361b874d7dcac144051e8ed5df3a3`.
I was an isolated agent outside proof development and received the fixed proposal and its allowed inputs without proposer discussion, defenses or prior findings on the proposal.
I checked the cited results at their uses and the scope against the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
The direct sources suffice for these uses.
I treated their established results as inputs without repeating their underlying literature audits.
This proves a restricted sign estimate and leaves the general Task open.

### Reductions and the two summands

The nullity difference in C399 applies to the rational group ring, a subring of the one with integer ranks by hypothesis.
Thus all factor dimensions needed after rational intersections and quotients are integers.
The determinant hypothesis supplies the C676 heights, with zero height on the zero and full spaces.
Injectivity and dimension balance give dense image, including after dropping zero summands.
The empty system and a single full space have value zero.
An equality on a proper rational subspace splits the problem into two smaller dimensions by C2431.
Otherwise integrality gives the one unit of slack in (3).
Testing \(K_i\) rules out \(d_i=r_i<n\), and testing a line in two kernels rules out such a line for three summands.
The second reduction has dimension \(\sum d_i-n\ge0\), strictly smaller than \(n\) whenever (4) fails.

For two summands the reduced word rule and conjugation give precisely the free real inputs of C691 (5).
The sum \(SS^*\) has no kernel, so its traced logarithm counts twice the omitted-zero logarithm of \(S\).
In the Schur complement on \(P_i\) the identity remains after eliminating \(N_i\) from the positive trial.
By polar decomposition on \(N_i\), the logarithm on the eliminated corner is \(\ell_{N_i}(B)+\ell_{N_i[B]}(H)\).
Subtracting the trial penalty and taking the supremum gives the stated comparison with \(F_{N_i}\).
C2421 supplies the entropy input for C692 (6) at every size used in its induction.
The two intersection dimensions sum to at most \(k\) on a prefix of dimension \(k\) and to exactly \(n\) at the end.
Increasing slopes therefore give the required lower bound \(\log\det B\).

### Constants and flags

For three or more positive summands the largest rank is at most three.
Choosing a largest minimizing space forces strict increase within each region, since an equal next slope would enlarge the minimizer by taking its preimage.
The intersection tests in C2431 (3) then permit C2421 on the complementary ranks.
I checked \(1000(L+(l-u)\log((l-u)/l))\) by rational intervals using the series through \(j=30\) and its stated geometric tail in C2421.
In increasing block size the nonzero entries lie within \(0.001\) above the following lower endpoints.
\[
 \begin{array}{c|rrr}
 u=1 &172.157&292.199&381.842\\
 u=2 &-115.525&156.698&\\
 u=3 &-231.050&-143.406&
 \end{array}
\]
The two half-rank entries vanish exactly with the ordinary entropy bound.
This verifies (5), including the negative roundings.
Refinement can lose at most \(116\) for rank two and \(232\) for rank three in thousandths.
A negative rank-two bound requires both units in a single size-three piece.

On the individual flag, a final slope one would contradict (3) at its predecessor, as the remaining summands have total rank \(n-r_i\).
After the kernel, each positive block thus needs at least one place beyond its rank.
For rank two, a split consumes at least four places, with equal slopes there and sizes \(3,2\) in five places.
For rank three the only split in five places has ranks \(1,2\) on sizes \(2,3\).
Together with constant slopes these yield the stated minima by filling the smallest slopes first in the \(b_i(V)\) available places.
In particular the four-place minima in dimension five are \(3/2\) and \(7/3\) for ranks two and three.

### Coverage of the metric prefixes

All rank-one refinements have nonnegative bound.
With a single rank-two summand, a rank-one support of size at least three gives at least \(172\) against the refinement cost of \(116\) with loss below one.
Otherwise (4) forces support at least four for the rank two, where the proposed full or half choice loses at most one with nonnegative bound.
The only other partitions are \(3,1,1\) and \(2,2,1\), both in dimension five.

For \(3,1,1\), the gains \(292\) or \(2(3/4)172=258\) cover \(232\) within unit loss.
The remaining supports must be \(5,3,2\).
A full prefix of size at most three leaves at most two rank units after full increments, costing at most \(116\).
Otherwise the rank-three losses are at most \(1/3\) through size three and \(2/3\) at size four, matching the other losses of at most \(2/3\) and \(1/3\).

For \(2,2,1\), support \(f\ge4\) covers both costs.
At \(f=3,e=5\) the mixture leaves \(8\) with loss at most one.
At \(f=3,e=4\), two negative refinements force the same initial metric block of size at least three, since an earlier prefix would have total rank at most one.
The proposed weights then total at least \(10/3\) and \(25/6\) at sizes three and four.
One nonnegative refinement already suffices with the individual rank-one flag.

At \(f=2\), (4) leaves precisely the four listed pairs.
The pair \(3,5\) gives complementary ranks \(1,3,1\) in five coordinates, covered above independently of this case.
For \(4,4\), a zero rank-one contribution forces disjointness from both other kernels, giving total weight \(k\), and otherwise \(1+2(k-1)/2=k\) suffices.
For \(5,5\) the prefix margin is at least \((3-k)/6\) through size three.
For \(4,5\) with \(c=1\) it is at least \(1-k/3\) there.
At size four the actual ranks are \(2,2,1\), so the four-place minima suffice for both mixtures.
For \(4,5\) with \(c=0\), \(b\ge k+1-\min(k,2)\) implies \(b\ge2k/3\) except possibly at \(k=2,a=2,b=1\).
That prefix precludes a negative refinement on either summand, allowing all refinements simultaneously.
These choices work on every prefix of each fixed metric, as required before the infimum in C2431.

### Singular matrices

C2427 gives integer ranks on the required coordinate restrictions, so selection of independent shared columns and then rows needs no rank assumption on the free product.
The reduced residual stack has rank \(k=\operatorname{rk}Z\), and its row ranks sum to \(k\).
Thus (1) is needed only in that dimension, even with more than five original common inputs.
The rank-preserving contractions decrease the relevant Grams on unchanged supports, and the projected private heights do not increase.
Consequently the residual lower bound uses the original heights, and C2427 (2) retains the original private differences, each nonnegative by C676 (1).
Zero residual rank gives the same conclusion directly, including zero common inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2433_v1.md#statement) | Both determinant estimates, all finite factor counts and arbitrary private sizes with residual rank at most five. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2433_v1.md#argument) | Whole proof including the induction, all support and rank cases, numerical bounds and singular transfer. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integer dimensions on rational regular closures and preservation under actual inclusions. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, complement symmetry, normalization and inequalities for integral restrictions. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Real two-summand identity, positive trials and logarithm at zero. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Transformed compression and flag estimate (6) through size five. |
| [Finding](#finding) | [C2421](../../claims/Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Entropy constants (2) and (3), rational block tests and the dimension limit for the flag estimate. |
| [Finding](#finding) | [C2427](../../claims/Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Restricted addition tests, arbitrary nullities and preservation of the original private terms in (5). |
| [Finding](#finding) | [C2431](../../claims/Yin_C_A2431_v1.md#decision-reviewed-addition-flags) | Both reductions, rank ratios, metric and individual flags and their allowed convex combinations. |
