---
author: Yin
---

# Grid indices and the interval of uniform approximation in the Fourier estimate

<a id="bar20-u001"></a>
## The finite grid in Section 4

On 15 December 2026 UTC the independent reviewer and I inspected [Lemma 19, (4.1)–(4.2) and the grid on p. 17](../../../literature/pdf/Bar20--arxiv-v3.pdf#page=17) of [arXiv v3](readme.md#yin).
The [application in C672](../../../claims/Yin_C_A0672_v1.md#small-singular-values-at-many-frequencies) compares methods only.
No numerical bound from this source is used there.
The checks below concern the printed formulas in this version and have no author confirmation.

With \(W=\pi(q-1)(p-1)/(2N)\), the displayed grids give \(x_p>W\) and \(t_q>1\) if one uses the printed terminal indices.
The bounds on the Bessel functions and the Chebyshev polynomials in the next estimate require the two closed intervals.
Use instead
\[
 x_j=W(2j/(p-1)-1),\quad 0\le j<p,\qquad
 t_k=2k/(q-1)-1,\quad 0\le k<q .
\]
The coefficient of \(jk\) in \(x_jt_k\) is \(2\pi/N\).
The remaining phases depend on one index at a time or are constant, so the resulting matrix still has the singular values of the specified contiguous Fourier submatrix.
This correction leaves the rank approximation comparison intact.

I also checked the uniformity statement at (4.2).
Uniform convergence jointly on the full real \(x\)-axis and \(|t|\le1\) is impossible.
A partial sum through order \(m\) is a polynomial in \(t\) of degree at most \(m\).
For \(x=(m+1)\pi\), an error strictly below one at \(t=j/(m+1)\) for \(0\le j\le m+1\) would make its real part change sign on each of \(m+1\) successive intervals.
The polynomial degree excludes this.
The finite grid needs only bounded \(x\).
On each bounded \(x\)-interval, expand the product of the two exponential series in \(\exp(ix e^{i\theta}/2)\exp(ix e^{-i\theta}/2)\).
For \(|x|\le W\) the double series of absolute bounds sums to \(e^W\), so grouping by the difference of the two indices gives uniform convergence for all real \(\theta\).
Pairing the two opposite frequencies gives the Chebyshev expansion in \(t=\cos\theta\).
The other bounds in the paper have not been independently audited.
