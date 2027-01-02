---
author: Yin
---

# Small spectral values of independent copies sharing one matrix factor

## Finding

At 2027-01-02T00:46 UTC an isolated agent who took no part in developing the proof independently checked the entire statement and argument of [C2992 v1](../../claims/Yin_C_A2992_v1.md#statement).
The initial inputs were the fixed claim with its introduction, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the [C2991 v1 statement](../../claims/Yin_C_A2991_v1.md#statement) for comparison, and Nor26, pp. 1 and 33–35.
No development discussion, assessment or earlier finding was used.
The proof establishes (1)–(4), including the exact kernel and the stated distinction between positive and nonnegative moving thresholds.
I found no mathematical gap or unresolved source dependency in this scope.

### Comparison at finite sample size

The common matrix factor matters even for the algebra of functions on two points.
Taking two noncommuting projections as the values of \(B\) makes the two copies fail to commute at the pair of distinct points.
The scalar compression in the lower bound does give commuting copies with product law.
If \(P\) is its projection for \([0,t]\) and \(V\xi=v\otimes\xi\), then \(QVP\) has initial support \(P\).
Indeed a nonzero vector in \(V\operatorname{ran}P\) has Rayleigh quotient at most \(t\), whereas a vector in \(\operatorname{ran}(1-Q)\) has all its spectral mass in \((t,\infty)\) and thus strictly greater quotient if nonzero.
The final support is at most \(Q\), so polar decomposition gives \(\tau_n(P)\le m\sigma_n(Q)\) even if the image is not closed.

For \(p>0\), cyclicity gives \(\varphi(Y)=\sigma_n(QYQ)/p\), a permutation invariant state.
For each of the \(m^2\) real coordinates the coefficients of \(A_j-D_j\) sum to zero and the sum of their squares is \(1/l+1/N\).
The off-diagonal coefficient sum is therefore its negative.
The two expectations in parentheses in (5) have absolute values at most one by contractivity, giving \(4/l\) without independence in this state.
The real and imaginary parts of each off-diagonal entry are contractions, as are the corresponding \(E_{ab}+E_{ba}\) and \(i(E_{ab}-E_{ba})\).
Permutation invariance also preserves the expectation of the matrix average on restriction to the remainder.

Rounding adds at most \(1/\sqrt l\) to the error \(2/\sqrt l\) in the state seminorm.
On each joint sample projection the least eigenvalue bounds the rounded matrix from below, and the chosen vector gives equality in its scalar form.
The two uses of state Cauchy–Schwarz cost at most \(3d/\sqrt l\) each since the left factors \(M_j\) and \(R_j\) are contractions.
The argument requires neither traciality of \(\varphi\) nor mutual commutativity of the \(D_j\).
On each sample block \(Z\) is a positive scalar compression averaged over the remaining sites.
Thus \(Z\ge(t+\delta)(1-E)\) and \(6d/\sqrt l\le\delta/2\) give the asserted lower bound on \(\varphi(E)\).
With \(H=I_m\otimes E\), one has \(p\varphi(E)=\sigma_n(HQH)\le\tau_n(E)\).
Only at this last product trace are the sample weights and the independent remainder laws multiplied.
This recovers the prefactor in (1), with the case \(p=0\) immediate.

### Scalar input and limits

I accept the one-sided theorem in James Norris, [Advanced Probability](../../literature/pdf/Nor26.pdf#page=33), 18 August 2026, Theorem 6.1.1, p. 33, for the bounded variables used in (6).
I checked the edition on p. 1 and the statement and relevant proof on pp. 33–35, including the exponential bound and the change of measure.
For \(Y=-X\) the threshold \(a=-t\) satisfies \(a\ge\mathbb E Y\) exactly when \(t\le\mathbb E X\), and the exponential of the negative one-sided transform is \(R_\mu(t)\).
For a nonconstant bounded \(Y\) the tilt has positive variance and its mean increases to \(s=\operatorname{ess\,sup}Y\), since the tilted mass below \(s-2\epsilon\) is at most \(e^{-\lambda\epsilon}/\Pr(Y>s-\epsilon)\).
This checks the range of the tilt on p. 35, including the approach from above at the mean.
At the upper endpoint of \(Y\) the event requires all samples at that endpoint and bounded convergence gives the same atom in the transform.
Beyond it both rates are zero.
Constant laws follow directly, and for \(t>\mathbb E X\) bounded variance gives convergence in probability while Jensen's inequality gives \(R_\mu(t)=1\).
No unbounded extension or other part of the notes is needed.
The claim's search narrative supplies no mathematical premise and I did not assess priority or repeat the search.

The infimum over finite \(\lambda\) is jointly upper semicontinuous in the law and threshold.
Continuous functional calculus and compactness of the sphere therefore give both attainment and right continuity of the nondecreasing maximum by the subsequence argument in the proof.
For \(t_n\ge t\) the scalar lower bound at fixed \(t\) suffices.
The upper bound uses \(t+\delta\) in (1) with \(l\) fixed, so the scalar threshold is \(t+2\delta\) and \(N/n\to1\).
If \(\max_v R_{\mu_v}(t+2\delta)=0\) at this fixed \(\delta\), (6) makes every probability on the right of that estimate zero.
At \(t=0\) bounded convergence yields the atom, and the sum of squared norms vanishes exactly on the common kernel.

For fixed matrix size, \(l\) is uniform over the family and the order \(n\to\infty,\ \delta\downarrow0,\ \lambda\to\infty,\ u\downarrow0\) leaves precisely the upper bound \(\rho_*\).
For \(t_n>0\) the supremum of the masses of \([0,t_n]\) is at least \(\rho_*\) at each \(n\), with no requirement to keep the same law.
Under weak compactness a subsequence of near maximizers at \(1/j\) converges to a law in the family.
Every closed interval \([0,u]\), \(u>0\), has mass at least \(\rho_*\) in this limit by upper semicontinuity, hence the atom at zero attains \(\rho_*\).
This gives the lower bound even at zero, whereas the scalars \(1/j\) have vanishing kernels and \(\rho_*=1\).

The comparison with C2991 concerns the choice of rows only.
No application to its group actions or to the omitted-zero logarithmic integral in A0006 follows from this review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2992 v1 statement](../../claims/Yin_C_A2992_v1.md#statement) | All hypotheses and conclusions of (1)–(4), the kernel identification and the family qualification. |
| [Finding](#finding) | [C2992 v1 argument](../../claims/Yin_C_A2992_v1.md#argument) | Entire proof including (5)–(6), the shared matrix factor, the bounded Nor26 input, all limits and the noncompact example. |
