---
author: Yin
---

# Review of the logarithmic moment criterion on two ergodic levels

## Finding

At 2026-12-25T02:24 UTC I independently checked the full statement and argument of [C1835 v1 through its initial decision](../../claims/Yin_C_A1835_v1.md#decision-initial) for Yin.
I had no part in developing the proof.
I read the fixed proposal and its mathematical inputs in isolation, without proposer discussions, defenses or prior findings on the submission.
The proof establishes the stated criterion for every fixed real \(u\) and every \(k>0\).
I found no mathematical gap.

The Brown law also holds when the quotient has scalar modulus almost everywhere.
In that case solving the resolvent equation gives \(f_p=\log|A|\) as a scalar function independent of \(p\).
The logarithmic integrability and determinant identity of [C1824](../../claims/Yin_C_A1824_v1.md#statement) apply by [C1825 (3)](../../claims/Yin_C_A1825_v1.md#each-weight-separately).
For \(z\ne0\) the potential in [C1833](../../claims/Yin_C_A1833_v1.md#the-radial-parameter) becomes \(\max(\log|z|,\mu(1/2))\), and at zero it is \(\mu(1/2)\).
This is the potential of uniform phase at the single radius \(e^{\mu(1/2)}\), including on that circle.
Otherwise strict decrease gives a unique inverse parameter on the support, with one-sided values at finite ends.

For the left factor \(e^uB/b_u\), boundedness gives the lower tail comparison and the exponential bound on its small singular values pays for the \(\sqrt t\) displacement in the upper comparison.
The fixed shifts fit within \(2t\) and \(t/2\) for large \(t\), and the error has every polynomially weighted tail integral finite.
For \(k\ge2\) integrating \(s^{k-2}(w-s)_+\) gives \(w^k/(k(k-1))\).
In C1831 (5) and (8) the lower comparison follows from \(D_{2s}\le D_{5s/4}\le J_{5s/4}\le M_s+e^{-s/2}/2\), and the upper from \(M_s\le J_s\le D_{s/2}+e^{-s/2}\).
Thus dilation and integrability on bounded ranges justify (2) in both directions.
Away from \(d=0\) the bound integrates for \(q>2k\) even, since all powers of the logarithmic factor are integrable in \(p\).
This covers the complement of the support, and C1831 already covers \(0<k<2\).

At variance zero the fixed labels satisfy the approximation hypothesis at every required order by C1831 and by C1832 at a finite endpoint.
Hence C1834 supplies a single transfer function \(b\) in all finite moments.
For \(p\ge p_0\) pointwise order bounds \(f_p-u\) by \(g\), and for \(p<p_0\) it bounds \(u-f_p\) by \(-g\) in the strictly decreasing case.
For a constant mean the increment is always \(g\).
In a family of disjoint intervals each site occurs at most once as a left endpoint and once as a right endpoint.
Stationarity therefore bounds the expected gain per site by \(2\mathbb E(|b|-s/2)_+\), even when endpoints coincide between intervals.
This is \(O_q(s^{1-q})\) for every \(q>1\), sufficient for (2) by taking \(q>k\).

For positive variance the common moment bounds and varying block limits hold locally at the inverse parameter, including a finite end, by C1831 and C1832 with [C1829 (1), (3) and (4)](../../claims/Yin_C_A1829_v1.md#statement).
The sign choice preserves the Gaussian limit.
On \(sd\le1\) every sequence with \(s\to\infty\) has a subsequence with \(sd\to z\in[0,1]\) and parameter tending to \(p_0\), using a single representative in the constant case.
C1830 gives a strictly positive limit of \(sD_s(u,p)\) there, which rules out failure of (4).
For \(k>2\) the upper estimate after rescaling requires integrability of \(v^{k-3}(1+v)^{1-q/2}\), valid for \(q>2k\).
Integrating the lower estimate to \(1/d\) gives the matching order \(d^{2-k}\) for small positive \(d\).
For \(k=2\) the same range gives logarithmic growth and the remaining upper integral is bounded.
At \(d=0\) the lower integral diverges for every \(k\ge2\).
Tonelli and the Brown law give (1), with divergence at three for the positive continuous interior density and at two for the point mass.
The finite-end assertion leaves the behavior to the integral test and claims no specific realizing example.

I found the source coverage adequate at the invoked scope.
For potential uniqueness I checked the hypotheses against [Haagerup and Schultz, Theorem 2.7, pp. 7–8](../literature/HS07/Yin_U002.md#hs07-u002) as cited through C1833.
Both \(D\) and the proposed law have integrable positive logarithm in their respective singular and radial distributions.
I used the recorded source inspection and the proved prerequisites at their stated scopes without reauditing the original external proof or the full chains behind those prerequisites.
This finding concerns C1835 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1835 statement](../../claims/Yin_C_A1835_v1.md#statement) | Both weights nonzero, every fixed drift and positive order, all support cases and thresholds. |
| [Finding](#finding) | [C1835 argument](../../claims/Yin_C_A1835_v1.md#argument) | Whole proof including the scalar Brown law, normalization, integrated gains, order comparison and both variance alternatives. |
| [Finding](#finding) | [C1834](../../claims/Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Fixed labels, approximation at all orders and the transfer function in (3). |
| [Finding](#finding) | [C1833](../../claims/Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Radial potential, uniqueness and positive continuous density on the logarithmic interior. |
| [Finding](#finding) | [C1832](../../claims/Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Pointwise order, strict decrease of the mean and uniform approximation and limits at both finite ends. |
| [Finding](#finding) | [C1831](../../claims/Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Group assumptions, moments below two, quantile approximation, comparisons (5)–(8) and the left factor. |
| [Finding](#finding) | [C1830](../../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Disjoint intervals, drift bound and varying Gaussian block limit in (1)–(2). |
