---
author: Yin
---

# Independent review of finite certificates for small variance losses

## Finding

At 2026-12-27T23:13 UTC, an isolated reviewing agent outside proof development checked the complete [candidate](../../claims/Yin_C_F0846_v1.md#decision-star-certificate-candidate) for Yin.
The initial review used the fixed argument, its stated inputs and the linked array conventions, with no development discussion, author defense or prior review finding.
The verdict is affirmative for the entire Claim, including the perturbation bound.
I found no mathematical gap requiring repair.
I checked the use of the compact limit reduction at its stated hypotheses and conclusions, including the realization and sampling arguments.
This finding does not independently certify the entire earlier truncation theory or close Axis A.1.

### Normalization and approximation

Reversing a paired word and its rooted walk preserves the real tree weight.
Selfadjointness replaces the product of matrix coefficients by its adjoint in the reversed term.
The normalized traces therefore occur in conjugate pairs or are real, so taking their real parts preserves each moment.
For a star, the factor \(t^{h-1}\prod_e\theta_{j(e)}\) is at most one by retaining one \(\theta\) and grouping the other factors as \(t\theta_j\).
This verifies the bound by \(B_K\), including at \(t=0\).
The affine dependence argument reduces the convex hull to the continuous image of a compact simplex times \(K+1\) copies of \(\Theta\).
The barycenter equations and the parameter constraints thus give a finite polynomial description with auxiliary real variables.

Disjoint edges use independent site draws even when the drawn sites can coincide.
In a tree every nonstar set of at least two edges contains such a pair, giving a bound \(\delta^2\) before division.
For stars with at least two edges the conditional product outside \(H\) is bounded by \(\rho t_i\).
On \(H\) the weight \(2t_i/(n\delta)\) cancels the half in every star with at least two edges and gives exactly the normalized contribution there.
For a singleton of color \(j\), symmetry cancels both cross terms in \(\delta(a_j-b_j)\).
Its positive part is at most \(\Pr(H)^2\), hence \((a_j-b_j)_+\le\rho\).
The additional masses at \(t=0\) leave all higher stars unchanged.
For the resulting unnormalized sum \(U\) of total mass \(L\), the individual substitution errors are at most \(\rho\), so
\[
 \|W_K/\delta-U\|_\infty\le B_K\rho,\qquad
 \|U-U/L\|_\infty=(L-1)\|U/L\|_\infty\le gB_K\rho .
\]
This gives (3) uniformly in the site count.

For the converse construction the mixture is fixed before \(\epsilon\downarrow0\).
Taking \(n\epsilon\to\infty\) makes rounding negligible for its finitely many classes.
With \(p_s\) the reserved proportions and \(p_0\) the remaining proportion, the two ordered cuts contribute \(2p_0p_st_s\theta_j^s\) to \(m_j\).
The remaining square adds \(p_0^2\epsilon\sum_{t_s=0}w_s\theta_j^s\), so \(\delta/\epsilon\to1\).
In a star of size \(h\ge2\) the corresponding reserved factor is \(p_sp_0^ht_s^h/\delta\to w_st_s^{h-1}/2\), and the remaining rows contribute \(O(\epsilon^h/\delta)\).
This also handles mixtures supported entirely at \(t=0\).
Together with compactness and (3) this proves both inclusions for the fixed-order limit set.

### Quantifiers and finite search

The free target is compactly supported.
Under (1) the truncated tables from the compact limit reduction have \(\delta\to0\), so the bound \(n m_j/(n-1)\) gives (L-off) at each fixed threshold for each listed letter.
The limit set at that same \(K\) stays at distance at least \(c\) from zero.
Conversely, failure of all bounds allows a table for each \(q\) with \(\delta>0\) and \(\|W_q\|_\infty<\delta/q\).
Since \(\delta\le g\), all fixed moments approach their targets.
If \(\delta\) does not tend to zero, compactness of \([0,1]^g\) gives a convergent subsequence of deficit vectors with a positive limit in at least one coordinate.
The changing-table construction then yields zero diagonals, a nonzero limiting tail on that letter and almost sure weak convergence, which gives mean weak convergence by bounded testing.
Otherwise (3) at the single order excluding zero gives the contradiction.
An unused listed letter already produces zero at its coordinate direction, consistent with the all-letter quantifier.

With the stipulated exact real polynomial decision subroutine, algebraic coefficients permit effective rational majorants \(B_K\).
Compactness turns the first test of (4) into infeasibility of a barycenter in the closed box of radius \(2c\).
Cubing the second test and asking for a violation of (5) likewise require only finite polynomial comparisons.
For each sampled tree the second moment of the error is at most \(4(K+1)^2/r\) by the collision bound, valid also for the single-edge averages.
The probability that any error exceeds \(\gamma\) is less than \(1/2\).
The bounds \(g\gamma\le\eta/4\) and \((2cg+B_K)\gamma\le c\eta/2\) suffice for the transfer, including \(\delta=\eta\).
Zero deficit is automatic.
Any valid \(K,c_0\) allows a rational \(0<c<\min(1,c_0/2)\) and then sufficiently small rational \(\eta>0\), so enumeration succeeds in every positive case.
There is no negative stopping guarantee or claim of a numerical run.

### Perturbations

The full word list includes terms previously zero.
The normalized trace of a product changes by at most \(K A^{K-1}\epsilon\) by telescoping in operator norm.
For each pairing the same coefficient change multiplies the difference between the full and tested tree averages, bounded by the sum of at most \(K\) edge deficits.
Thus the total error is at most \(N'_K K^2 A^{K-1}\epsilon\delta\), verifying the radius and the retained constant \(c/2\).
With \(g,K,c,A\) uniform the count and norm estimates are independent of the output order.
The array reduction is applied with that order fixed in each limit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0846_v1.md#statement) | All finite tables, equivalence, fixed-order limit set and positive-case termination. |
| [Finding](#finding) | [Star polynomials](../../claims/Yin_C_F0846_v1.md#stars) | Expansion, coefficient bound and compact polynomial representation. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_F0846_v1.md#upper) | Uniform bound (3), including singleton correction and normalization. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0846_v1.md#realization) | Attainment of every convex combination including zero-size directions. |
| [Finding](#finding) | [Certificate](../../claims/Yin_C_F0846_v1.md#certificate) | Both implications, exact tests (4) and (5), enumeration and perturbation radius. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity on the specified list for the mean weak test. |
| [Finding](#finding) | [Array conventions](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, scaling, (L-off) and (D-trunc). |
| [Finding](#finding) | [Tree moments](../../claims/Yin_C_F0840_v1.md#uniform) | Independent site averages, normalized trace, full moments and deficits. |
| [Finding](#finding) | [Compact limit reduction](../../claims/Yin_C_F0843_v1.md#statement) | Fixed quadratic, compact target, convergence of truncated tree moments and tail bound. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0843_v1.md#finite) | Collision estimate with replacement applied to the enlarged finite list. |
| [Finding](#finding) | [Changing tables](../../claims/Yin_C_F0843_v1.md#realization) | Construction at limiting deficits, weak convergence and tails. |
