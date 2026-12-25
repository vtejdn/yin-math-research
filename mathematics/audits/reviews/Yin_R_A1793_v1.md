---
author: Yin
---

# Disjoint interval gains under a small negative drift

## Finding

At 2026-12-25T02:05 UTC I independently reviewed the full [C1830 proposal](../../claims/Yin_C_A1830_v1.md#decision-initial) dated 2026-12-25T02:03 UTC.
I worked in a separate agent context outside proof development, with the fixed proposal, the cited mathematics at its invoked scope and the applicable rules.
I received no proposer discussion, defense or earlier review of this proposal.
Both (1) and (2) follow as stated.

The empty family and the sum of the positive site values bound the finite optimum below and above.
Thus the mean contribution of a remainder of length less than \(N\) is at most \(N\mathbb E Z_0^+\).
Concatenation and at most one split per cut trap both limiting densities in the same interval of width \(t/N\) for every \(N\), proving (3) without ergodicity.

At each dyadic length the maximal pieces of an interval have at most two boundary parents, each contributing at most one child.
Disjointness prevents charging the same piece twice when one sums over all aligned candidates.
Below \(m_*\) the exponent \(q/2-1-\eta(q-1)>0\) gives (5).
Above \(m_*\) the exponents in the two regimes are \(-1/2\) and \(-q/2\).
The resulting bounds for the two regimes are constant multiples of \(B^2/t\) and \(B^q t^{-q/2}d^{1-q/2}\), respectively, which give (1) with a constant depending only on \(q\).
For \(m_*<1\) the lower range is empty and the same tail bounds apply.

The complete blocks of each selected interval form at most one interval.
Even when there is no complete block, splitting at the intervening block boundary if necessary leaves at most two fragments of length at most \(m\).
The four-piece allowance per length therefore covers both fragments with one charge \(\epsilon t\).
After multiplying (5) by \(t\), the remaining scale factor is \((m/t^2)^{q/2-1}\le\delta^{q/2-1}\).
The single finite-volume error from (3) has coefficient \(c+\epsilon\), as in (6).

For the independent model, a nonzero term of order \(2r\) uses at most \(r\) distinct indices.
This yields the required square root bound by taking \(2r\ge q\), while only pairings survive in each normalized even moment and the odd moments tend to zero.
Independence gives the joint characteristic function limit with variance \(\delta V\) per block.
In C1216 (15) the cost is \(ct/b\) and the drift is \(d/b\), so their product tends to \(ca/b^2\).
Since \(b^2v_0=V\), the rescaled gain is exactly the limit in (7), including \(a=0\).
For \(V=0\) the deterministic comparison sequence has zero optimum.

At fixed \(L,\delta\) the optimum divided by \(t\) is continuous in the normalized block sums and bounded by the sum of their absolute values.
Their \(q\)-norms are bounded by \(B\sqrt m/t+dm/t\), with \(dm/t\to\delta a\), so truncation justifies comparison of expectations for varying laws.
The multiplier \(t^2/N\) tends to \(1/(L\delta)\).
The two applications of (6) compare with costs \(1-\epsilon\) and \(1+\epsilon\) in units of \(t\).
Sending \(L\) to infinity first removes both boundary errors, then \(q>2\) removes the fragment errors as \(\delta\) decreases to zero.
Continuity in the cost gives (2) as \(\epsilon\) decreases to zero.

The cited sources suffice for these uses.
I checked the [independent weight and drift limit](../../claims/Yin_C_A1216_v1.md#an-independent-weight-with-small-drift), including its interval convention and zero drift endpoint, and the [characteristic function and smoothing argument](../../claims/Yin_C_A1829_v1.md#passage-to-the-limit), which applies once the Gaussian moments are established.
The [earlier dyadic estimate](../../claims/Yin_C_A1789_v1.md#the-dyadic-bound) gives the stated comparison at the square root scale, with a bounded contribution per scale inside its squared sum.
The proposal proves the cutting and decomposition steps directly.
I found no missing source at this scope and made no assessment of Task completion or of applications to other processes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1830_v1.md#statement) | Stationary integrable optimum, uniform moment hypothesis, all costs and nonnegative drifts in (1), varying laws, joint block limits and endpoints in (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1830_v1.md#argument) | Whole proof, including (3)–(7), both comparison sequences and the ordered limits. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Interval optimum (7), independent Haar logarithm, variance, moments and small drift limit in (15). |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Cutting in (4) and the aligned dyadic comparison. |
| [Finding](#finding) | [C1829](../../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Passage from Gaussian moments to weak convergence in fixed dimension. |
