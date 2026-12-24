---
author: Yin
---
# Simultaneous stabilization of finite clock evolutions

## Finding

At 2026-12-24T11:09 UTC I independently checked the full statement and proof of [C1637 v1 through its initial decision](../../claims/Yin_C_A1637_v1.md#decision-initial) for Yin.
I was a separate agent with no role in the proof's development.
I received the fixed proposal, inspected its two mathematical references at the indicated interfaces and checked the standard Poisson identities below.
I had no proposer discussion, defenses or earlier review conclusions.
The argument establishes the claim under (1), including one radius per site for the entire time interval and all finite supersets simultaneously.

### Clock comparisons

For \(m\) ordered distinct points at one site the count factor is \(j!/(j-m)!\).
Multiplying the Poisson probability by this factor and by \(M^{-m}\) from the time and mark densities gives the count probability for \(j-m\).
Independence gives the product formula across sites.
Even with repeated sites the expected count of descending paths of length \(k\) is bounded by \((b_L M)^k/k!\).
An infinite backward search in a finitely branching tree would give paths of every length, an event of probability zero by this bound.
Countability allows all sites and all integer \(L\) at once.
The recursion for the auxiliary process is measurable, covariant and uses only earlier points for its pre-update values.

On a finite ball the possible flip sequences form a finite tree with measurable branching tests over countably many choices.
Every prefix extends, for example by taking the ball itself at each subsequent point.
On restriction to a smaller set the omitted current bits can be supplied as part of the arbitrary exterior assignment.
Thus all the discrepancy indicators at \(t-\) depend only on the past given the original data, even when witnesses are chosen after seeing later marks.

At a first disagreement the two previous center bits agree.
Comparing each threshold to the full rate at the same \(Y^L(t-)\) charges each exterior site at most once in each comparison.
An interior mismatch at distance \(j\) forces the earlier discrepancy on the included ball of radius \(R-j\).
This gives (3) uniformly, so the union of marks that can cause a first disagreement lies in one interval of length at most twice (3).
Inserting the point leaves the past unchanged, and integration in \(dt\,du\) incurs no further factor of \(M\).

### Transport and radius

Right translation by \(g^{-1}\) takes a pair \((o_i,(g,h))\) to \(((g^{-1},i),o_h)\).
The layer, weight and earlier discrepancy transform together, so summing over \(g,i,h\) gives precisely the exchange in C1414.
The incoming layer sum is bounded pointwise by \(Ce^{-cj}\) before taking the expectation against the discrepancy.
This handles dependence on the entire reference field, including the layer \(j=0\).
Weights between different components vanish by (1) for arbitrarily large \(j\).

For \(R\le L\) the weighted constant term is at most \(4nC\) and the integral coefficient is at most \(K=2C/(1-e^{-c/2})\).
After \(k\) iterations at time one the remainder is at most \(n e^{cL/2}K^k/k!\), which tends to zero for each fixed \(L\).
The resulting bound \(4nCe^K\) is independent of \(L\) and of ball growth.
Taking \(L=R\) bounds the probability of two distinct center histories by \(4nCe^K e^{-cR/2}\) for integer \(R\), since at least one must differ from the auxiliary process.
Rounding down a real radius costs at most a factor \(e^{c/2}\).
Restriction makes agreement persistent, so testing the given ball detects the event \(R_y\le R\) and gives the common history on it.
This final test needs no auxiliary field and uses only the ball data once the background is fixed.
The countable intersection of the full measure events gives simultaneous agreement at every site.

### Sources and limits

C1414 supplies the stated nonnegative transport identity, also derived directly here.
C1636 is motivation only.
Its estimate (2) assumes inclusion of the block, and the squared norm bounds alone give no exponential distance tail.
An application would still have to verify (1) for the chosen family of finite rates, including partially omitted blocks.
The proposal makes no such application or separate example claim.

The clock calculation locally proves the relevant cases of the Mecke equations.
For attribution I checked Günter Last and Mathew Penrose, [Lectures on the Poisson Process](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf) ([LP17b](../literature/LP17b/readme.md#yin)), version of 21 August 2017, Theorems 4.1 and 4.4, equations (4.2) and (4.11), pp. 27 and 30.
The intensity on a finite list of sites is counting measure times \(dt\,du\), with finite mass, and the tests are nonnegative and measurable after fixing the independent data.
The source statements match these uses.
The proposal omits this attribution, which can be added without changing the proof.
I checked the local derivation independently and did not audit the book's proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1637 statement](../../claims/Yin_C_A1637_v1.md#statement) | Full hypotheses, equivariance, simultaneous stabilization, determination with fixed background and uniform radius tail. |
| [Finding](#finding) | [C1637 argument](../../claims/Yin_C_A1637_v1.md#argument) | All three sections, including clock insertion, backward construction, permitted histories, mark bounds, transport, iteration and local determination. |
| [Finding](#finding) | [C1414 transport](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Exchange of expected sums for the covariant nonnegative transport on a distance layer. |
| [Finding](#finding) | [C1636 statement](../../claims/Yin_C_A1636_v1.md#statement) | Scope of the proposed application of the block comparison only. |
