---
author: Yin
---

# Upper tail of an alternating block inverse

## Finding

At 2026-12-24T16:27 UTC I independently checked the full statement and argument in [Yin C A1708 v1 through its initial decision](../../claims/Yin_C_A1708_v1.md#decision-initial).
I was a separate reviewing agent with no role in developing the proof.
I read the fixed proposal and checked the cited comparison in isolation, without prior findings, development discussions or defenses.
The proof establishes all the conclusions for the stated discrete free products.
This finding covers the estimate itself and makes no assessment of a larger Task.

### Alternating powers

The summed matrix trace makes the squared two-norm the sum of the squared Hilbert–Schmidt norms of the Fourier coefficients.
Across an alternating cut the concatenation map on the two word supports is injective, so coefficientwise submultiplicativity gives (2) with constant one.
Multilinearity then gives continuity for each fixed product, and continuity of multiplication in measure in the finite tracial algebra identifies the affiliated limit.
Square summability supplies the required \(k\).
In a bounded two-norm neighborhood with the \(k\)-block norm at most \(3/4\), a segment of length \(l\) leaves at most \(2k\) letters outside the full blocks.
Thus (3) holds with \(\rho=(3/4)^{1/(2k)}\) and a uniform \(C_0\) covering the empty product as well.
Each positive block power has two possible nonzero entries and hence two-norm at most \(\sqrt{2}C_0\rho^l\).
The series converges absolutely in that norm and both telescoping identities pass to the limit in measure.
This also covers a vanishing letter, when the block square is zero.

### Uniform operator bound

Adjacent initial-factor projections are orthogonal, so after the first creation or diagonal action from the right, every remaining action is a creation.
For a prefix with coefficient matrices \(F_w\), the squared norm on a unit vector at one admissible tail is bounded by \(\sum_w\|F_w\|_{\mathrm{HS}}^2\).
Distinct tails have disjoint outputs, including the empty tail.
The adjoint of the annihilation string is a creation string for the reversed adjoints, whose product has the original suffix two-norm by traciality.
There are \(l+1\) bounds \(C_0^2\rho^l\) and \(l\) bounds \(C_0^2\rho^{l-1}D\).
Each block power has operator norm equal to the maximum of its two segment norms, so summation gives the claimed constant independent of \(D\).

### Truncation and dimension

Testing the mean against constant rank-one matrices costs no trace normalization factor.
The discarded second moment tends to zero, giving \(o(t^{-1})\) for each mean and two-norm convergence of the centered truncations for fixed \(n\).
The norm of the perturbation times the centered inverse norm is eventually below \(1/2\), giving the bound \(4C_1t\) after restoring both means.
The difference before inversion now has right support equal to the direct sum of the two discarded spectral projections in reversed order.
The resolvent identity and equality of left and right support traces give the rank bound.
Since \(R_t\) is bounded, \(R-R_t\) is closed on \(\operatorname{dom}R\).
For its kernel projection \(q\) and \(p=\mathbf1_{(4C_1t,\infty)}(|R|)\), the strict cutoff forces \(p\wedge q=0\).
Thus \((1-q)p\) has initial support \(p\), so \(\mathrm t(p)\le\mathrm t(1-q)\) even at thresholds carrying atoms.

### Source scope

I checked Ricard and Xu, arXiv:math/0505302v2, [page 3](../../literature/pdf/RX06--arxiv-v2.pdf#page=3) for the three actions and [page 8](../../literature/pdf/RX06--arxiv-v2.pdf#page=8) for their order on reduced words.
The comparison is accurate.
The matrix estimates and tail transfer are derived locally, with no imported Khintchine inequality or unresolved source obligation identified.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1708_v1.md#statement) | All hypotheses, two-sided inverse, geometric decay, two-norm expansion and large-threshold tail bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1708_v1.md#argument) | All three parts, including measure limits, uniform constants, restoration of means and the domain and support comparison. |
| [Finding](#finding) | [Ricard and Xu](../../literature/pdf/RX06--arxiv-v2.pdf#page=8) | Pages 3 and 8 of the cited edition for the action decomposition only. |
