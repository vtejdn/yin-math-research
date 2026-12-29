---
author: Yin
---

# Opposite endpoint bounds and both orders of odd mixed moments

## Finding

At 2026-12-29T11:21 UTC I independently checked the full [C2315 proposal](../../claims/Yin_C_A2315_v1.md#decision-initial) through its initial decision, Git blob `bde7ce0ddc687d101333a23a997a5917c9b4446a`.
I was an isolated reviewing agent outside proof development.
I read the fixed proposal and then the relevant parts of C2215 and C2173, without proposer discussions, defenses or prior reviews.
The argument establishes the stated conclusions under (1), including sharpness in commuting probability models.
I found no proof gap.
This finding covers neither group-ring realization nor completion of A0006.

The common law and faithfulness transfer the injectivity assumption between the two operators.
With \(x=e^{-t}\), [C2173 (3)](../../claims/Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) gives the required lower bound under either test.
In its tail argument the first test supplies arbitrarily large starting depths by logarithmic divergence, and the second gives a positive starting mass by symmetry and unit norm.
The two recursions retain a positive lower bound on \(2^j F(t_j)\) in C2315 notation with \(t_j\) comparable to \(2^j\).
As in C2215, the weighted integral bounds \(L_+(t)\) by \(x^2\) in the first case, and the second test allows dropping the factor \(F(t)\le1\).

For (10), the sum of the two cuts is a projection bounded by one, so its trace against the upper cut of \(|T|\) is at most \(2F(s)\) even without commutation.
In (4) the shift of \(v\) cancels the \(s/\log s\) term.
At \(\delta=1\) the remaining coefficient of order \(s/(\log s)^2\) is bounded above independently of \(C_2\) apart from the term \(-C_2\), so the error in (11) is attainable throughout the stated range.
With \(\mu\) proportional to \(e^{-x_0}\), the ratio of the error to \(\mu e^{-2x}\) is \(O(e^{-3x_0})\) uniformly for \(x\ge x_0\).
Any negative infimum is approached on a bounded sequence, where the strict improvement rules it out even for discontinuous tails.

Strict convexity gives the unique positive root \(\beta<1\), and the correction with exponent \(\beta+1/2<2\) dominates the shift error.
For (13) the mean and second moment of the increments are \(\theta/x+O(x^{-1-\delta})\) and \(a^2+O(x^{-1})\).
At \(\theta=a^2/2\) the \(x^{-\xi}\) term contributes \(\xi^2a^2x^{-2-\xi}/2\) to leading order, uniformly dominating the logarithmic error for \(0<\epsilon\le1\).
The same lower bound works below the threshold.
The common starting point and scale therefore survive \(\epsilon\downarrow0\), contradicting \(F(\infty)=0\).
Above the threshold the correction with exponent \(p+\xi\) dominates the remainder at the root \(p\).

The sign in \(M_n=m_-(n)-m_+(n)\) matters for the converse.
Adding back \(m_+(n)\le n^{-2}(\log n)^{O(1)}\) preserves either upper bound, and the negative cut at real \(t\) has a uniform positive power weight for \(n=\lfloor e^t\rfloor\).
The forward shift by \(2\log t\) costs only \(O(\log t)\) in the main exponents.
Thus an eventual upper bound by the right side of (7) would give (4) at the forbidden equality.
An eventual bound \(M_n\le Cn^{-\epsilon}\) would imply (2) for \(0<\alpha<\min(\epsilon,1/2)\), contradicting the specified liminf hypothesis at \(\gamma=\beta\).
For the trace-preserving conditional expectation, polynomial contact at \(-1\) would give \(L_-(t)=O(e^{-t})\).
Cyclicity, subgroup restriction and sign invariance give the asserted zero pairings in (8), leaving at most \(O(n^{-1/2})\).

In (9) the errors \(n^{\rho-v}\) and \(n^{1-2v}(1+\log n)^d\) decay by a power uniformly over the minimum.
An \(o(1/x)\) bound on the difference at interior scales would sum geometrically to \(F(v'x)=o(1/x)\).
The integral of the difference diverges because each large depth \(z\) contributes length \(z(1/v-1/w)\) and (1) gives infinite mean positive depth.
Each decreasing summand has bounded sum-integral discrepancy on finite truncations, and the negative error is summable with weight \(1/n\).
For a subgroup \(K\) containing the support of \(T^2\), restriction preserves the \(j=1\) pairing, whereas each proposed term contributes zero or \(O(n^{-\eta})\).

In both examples \(H_-\) decreases continuously to zero.
Beyond \(2w_0\) the power model gives \(H_-=\alpha^\beta H\), while the derivative ratio in the logarithmic case is below two for sufficiently large \(w_0\).
The mixture has tail \(H\), the fresh sign restores symmetry, and the positive branch gives \(1-T^2\le4e^{-2W}=(1-U)^2\).
On the negative branch \(h(w)=\alpha w\) eventually in the power model.
In the logarithmic model the expansion of \(y/x\) has quadratic coefficient \((p+1)a^2\) in \(1/x\), yielding the claimed correction \(\theta=(p+1)a^2/2\) with \(\delta=1\).
The exact tail \(H(t+a)/2\) realizes each asserted order.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2315 statement](../../claims/Yin_C_A2315_v1.md#statement) | All hypotheses, both thresholds, upper bound equivalences, mixed moment consequences, group exclusions and sharp orders. |
| [Finding](#finding) | [C2315 argument](../../claims/Yin_C_A2315_v1.md#argument) | Whole proof including comparison at equality, uniform estimates, summation and both commuting examples. |
| [Finding](#finding) | [C2215](../../claims/Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Deduction of (1) from either of the C2173 tests under their hypotheses. |
| [Finding](#finding) | [C2173](../../claims/Yin_C_A2173_v1.md#decision-reviewed-one-sided-tests) | Single-pair upper cut tests and their lower tail estimate used through C2215. |
