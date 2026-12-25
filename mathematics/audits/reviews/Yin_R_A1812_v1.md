---
author: Yin
---

# Uniform singular tails for a moving lamp with inward drift

## Finding

On 2026-12-25T03:23 UTC I independently checked the full statement and argument of [C1849 at its initial decision](../../claims/Yin_C_A1849_v1.md#decision-initial).
I was the reviewing agent in a separate context and took no part in developing the proof.
I read the fixed proposal and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or earlier findings on this submission.
The proof establishes both estimates in (1) with absolute constants, including both endpoints of the coefficient range.

The scalar reduction preserves the trace of every power of the squared modulus because a contributing word has total shift exponent zero and hence zero exponent of the extra Haar letter.
The scalar equation in C1824 gives \(q_{A(x)}(p)=(1-a)|1-x|\) almost surely for every interior \(p\).
The only finite orbit of lamp characters consists of the trivial character, so the invariant mean is \(-\delta\) even with the extra parameter \(p\).
The Haar logarithm in C1216 has the opposite sign, which preserves its zero mean, variance \(\pi^2/12\) and absolute exponential moment.
Thus both bounded weights have integrable logarithms and C1824 (1) gives injectivity and zero log determinant.
The run cost in C1824 (2) agrees with the interval cost in C1216 (7) after merging adjacent intervals.
At zero mean complementation changes the expected optimum by at most one penalty.

The reflected recursion gives total upper gain equal to the finite optimum.
Telescoping the bounded state adds exactly \(\delta\) to its limiting mean per step for the lower correction.
At fixed \(t,s\), the exponential of the state also has vanishing mean change in the time average.
Independence gives the stated inequality before averaging, with equality at the root.
For \(u\ge0\) the exact tail of \(-G\) is \(2\arcsin(e^{-u}/2)/\pi\).
Integrating at \(u=b+w\) against \(dw\) and \(2w\,dw\) gives comparable first and second conditional moments for \(b\ge0\).
The lower bound on the first moment at \(b=0\) and the finite second moment at \(b=-\log 2\) cover the remaining range.
Together with \(V_j\le\log 2\), this gives the relative Taylor bounds, hence
\[
 (1-Cs)(k_t+\delta)\le e^{st}(1+Cs)k_t,\qquad
 (e^{st}-1)k_t\le\delta .
\]
These imply (2) with a fixed shift \(C'\).

Dividing the cumulant expansion by \(s\) gives the asserted small root and its \(O(\delta^2)\) error.
Writing \(w=at\), the change of argument in either endpoint for \(t k_t\) is \(O((w+w^2)/t)\), and the prefactor changes by \(O((1+w)/t)\).
The exponential bounds on \(h,h'\) absorb both polynomials after a reduction of the rate.
The choice \(s=c_0\delta\) covers drift bounded away from zero, including \(a=1/2\), where no positive root is needed.
The normalized finite optima are 1-Lipschitz in the drift because each site is used at most once.
This justifies (3) at \(a=0\) by passage to the limit.

The regularization at \(t/2\) contributes at least \(t/2\) above the singular logarithm on the whole closed threshold event.
The resulting coarse bounds absorb the extra powers of \(t\) for \(at\ge D\log t\) by decreasing the exponential rate.
In the complementary range \(2B\ge 2+c_2D\) suffices for the counting error, and the change in \(t^{-1}\Phi(at)\) over the shift \(2B\log t\) has the claimed order by differentiation.
Both profiles extend smoothly at zero with value \(v/2\).
For the second line of (1), the forward average on \([t+h,t+2h]\) gives the lower comparison in C1216 (11) up to \(e^{-2h}\), and the backward average on \([t-2h,t-h]\) gives the upper one up to its stated factor.
On these intervals the derivative of \(u^{-2}\Psi(au)\) is bounded by \(Ct^{-3}e^{-cat}\) after decreasing \(c\).
At \(h=\sqrt{t\log t}\) both averaging errors are \(O(t^{-5/2}\sqrt{\log t}\,e^{-cat})\), and \(e^{-2h}\) is negligible in this range.
Bounded initial intervals admit uniform constants by the norm bound \(\|X_a\|\le3\) and the finite cutoff.
In particular the error in the singular mass is integrable against \(t\,dt\) uniformly in \(a\), since \(t^{-3/2}\sqrt{\log t}\) is integrable at infinity.

The cited inputs supply the required comparisons and conventions, and I found no missing source for this proof.
This inspection covers their use in the scalar model and leaves the general prerequisite theorems at their existing assessments.
The proposed application to direct products and Task completion lie outside the statement reviewed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1849 statement](../../claims/Yin_C_A1849_v1.md#statement) | Injectivity, log determinant, both profiles and uniform errors for the full range of drift and depth. |
| [Finding](#finding) | [C1849 argument](../../claims/Yin_C_A1849_v1.md#argument) | All three sections, including both boundary corrections, the zero drift limit, the large drift range and recovery of the closed threshold mass. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Haar logarithm, interval optimum and clipping, exponential comparison with reversed logarithm sign and the monotone bounds (11). |
| [Finding](#finding) | [C1824](../../claims/Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Field hypotheses, invariant mean and formulas (1) and (2) for the normalized scalar quotient. |
| [Finding](#finding) | [C1831](../../claims/Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Removal of the extra free letter, scalar transform and ergodicity by character orbits. |
