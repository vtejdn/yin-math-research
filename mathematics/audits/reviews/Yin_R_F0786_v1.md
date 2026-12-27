---
author: Yin
---

# Independent review of the last diagonal step and the passage to general entry laws

## Finding

At 2026-12-27T16:29 UTC an isolated agent for Yin reviewed the complete [candidate of 2026-12-27](../../claims/Yin_C_F0782_v1.md#decision-diagonal-signal-candidate).
The reviewer took no part in development and received the fixed candidate, the specified dependency and application scopes and the governing rules, without development discussion or prior review findings.
The review verifies (1)–(3), the direct diagonal variant and the limiting witness under the stated approximation hypotheses.
I found no gap requiring repair.
This finding concerns the matrix estimate alone.
It does not establish a physical column representation, a restoration estimate or the conclusion of Axis B.

### Order of the minimizations and the estimates

At each positive ridge the preceding choices, including the corrections in \(A\), are fixed before adjoining the deterministic diagonal list.
The last objective is coercive by the bound with \(1-\lambda>0\) on the negative log determinant of \(X\) and the positive ridge on \(G\).
Its two stationarity equations give
\[
 \mathbb E\operatorname{Tr}(I-V^*V)
       =(\lambda+b\eta)n-\tau\operatorname{Tr}G .
\]
Indeed the \(T^{-1}\) term contributes \(\lambda n\) in expectation and the residual term contributes \(\operatorname{Tr}(G(\eta n G^{-1}-\tau I))\).
Conjugating \(I-V^*V\) by \(X_-^{1/2}\) gives \(X_--X\), so the trace loss is within the remaining allowance.
The bound on \(X^{1/2}\mathcal D\) follows by conjugating the inverse equation by \(X^{1/2}\).
Testing a coordinate before averaging gives the sup norm estimate for \(T^{1/2}D(w)\) with the ridge term, since its squared coordinate modulus is \(\mathbb E\|X^{1/2}D(w)e_i\|^2\).
Consequently (2) holds for the limiting diagonal even when the limiting seminorm has a kernel.

The old positive-ridge count concerns the retained directions.
Its fraction \(\beta\) is uniform over the allowed deterministic spaces, hence available before the last parameters are chosen.
For example, also taking \(\lambda+b\eta<\beta/8\) and trace tolerance \(\beta/8\) leaves fewer than \(\beta n/2\) singular values of \(V\) below \(1/2\), since each costs more than \(3/4\) in the deficit.
The integrated inertia argument is valid by congruence with \(X^{1/2}\) and the recordwise rank bounds on both inverses.
Intersecting the earlier input subspace with the inverse image of the good subspace for \(V\) thus preserves at least half the earlier count.
This uses no independence between the two events.

The test diagonal at positive ridge is \(T^{-1/2}LU^*\).
After the comparison and right multiplication by \(U\), its contribution is exactly \(J_\tau L\).
The error in (107) can only decrease under \(V\), and the retained coefficient norm at the limit is comparable to the preceding size \(v(c)\).
The earlier upper bound passes through \(V\) as well.
These limits use fixed size, a common subsequence for the finite lists and all outcomes, and then a constant set of successful outcomes along a further subsequence for the prescribed spaces.
Thus no limiting weight is inverted and there is no exceptional set depending on an individual coefficient.
An empty retained list forces \(v=0\) by (107).

### Uniform counts and distance

For each finite experiment the limiting columns of \(J\) still satisfy \(\mathbb E\|Je_i\|^2=1\).
The Gram matrix \(J^*J\) inherits bounded rank changes by closedness.
Weak signs of the quadratic coordinate tests, with the threshold variable included, give polynomially many sets \(S\) for the entire prescribed collection.
Hence a single concentration event gives \(\|J\pi_S\|_{\rm HS}^2\ge |S|/2\) for all sets of size at least \(\alpha n\).
At least \(|S|/(4C_*^2)\) singular values of \(J\pi_S\) must then reach \(1/2\), by the norm bound and the rank bound \(|S|\).
On these columns multiplication by the restricted diagonal with moduli at least \(z>0\) gives the threshold \(z/2\).
For \(z=\ell_\alpha(L)>0\) the perturbation costs at most \(z/4\) when \(C_*v(c)\le z/4\).
Otherwise the earlier count controls the positive maximum, including the case \(z=0<v(c)\).
For the direct list, (2) and the mean square force at least \(3n/(4C_*^2)\) entries to reach \(v_{\rm d}(w)/2\) whenever this size is positive.
One may include this fixed fraction in the same concentration test.
The zero diagonal size gives the zero weighted profile.

Both \(n^{-1}\operatorname{Tr}(I-\lim X)\) and \(|J(I-T_0^{1/2})|_2^2\) have means at most \(\zeta\).
Their bounded differences follow from those of \(X\) and \(J^*J\), respectively.
Taking tolerance \(\zeta/2\) in each and using \(JT_0^{1/2}=\lim X^{1/2}\) gives \(|J-I|_2^2\le 2(3\zeta/2+3\zeta/2)=6\zeta\).
The combined failure probability remains exponentially small.

### General laws

First take each finite experiment's ridge limit, then a common numerical subsequence at fixed size.
Include the prescribed limiting tests and each approximant's direct list in its finite experiment.
The limsup of the good events has probability at least their limsup probability and can be intersected with the full measure set of convergence of all raw matrices.
At each outcome in that intersection, compactness along successes gives one subsequence of witnesses for all coefficients and tests.
Continuity preserves the closed singular value inequalities for each positive limiting threshold, and the upper bounds persist even at zero size.
The upper bounds alone use all approximants on the full measure set.
The numerical sizes are limits of forms, with no expectation identity required of the selected witness.
The probability assertion is for each prescribed collection separately.

The witness conditions at fixed size have compact feasible fibers when nonempty.
The zero threshold makes the count automatic, and singular values, order statistics and the universal coefficient tests admit real polynomial quantifiers.
Successive coordinate minima on a nonempty fiber therefore give a Borel choice by the [recorded real quantifier elimination theorem](../literature/Cos00/readme.md#ordered-real-field), applied with the raw data as parameters.
This uses the recorded theorem at statement level.
The conditional test permits the witness to depend on the rectangle without conditioning on it.

For the sufficient condition, joint quantization of the fixed pair functions preserves independence across pairs and increases each column's \(L^2\) norm by at most \(1/\sqrt n\) under the stated modulus bound.
Grouping by smaller endpoint changes only one row and one column per array.
Factoring the preceding \(X_-^{1/2}T_-^{-1/2}\) from each term proves (102) without independence from the array.
The bounded weighted profiles and corrections admit a common numerical subsequence, and the fixed finite products converge almost surely.
Additional identities involving the original entries still require their own verification.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0782_v1.md#statement) | All hypotheses, (1)–(3), direct diagonal size and quantifiers over the prescribed tests. |
| [Finding](#finding) | [Last step](../../claims/Yin_C_F0782_v1.md#argument) | Fixed residuals, stationary equations, relative trace loss and concentration. |
| [Finding](#finding) | [Both signals](../../claims/Yin_C_F0782_v1.md#limit) | Transfer of retained directions, both simultaneous lower counts, upper bounds and distance. |
| [Finding](#finding) | [General laws](../../claims/Yin_C_F0782_v1.md#laws) | Order of limits, measurable events, existential witness and the sufficient pair array hypotheses. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Ordinary steps](../../claims/Yin_C_F0778_v1.md#statement) | Finite experiment, deterministic prescriptions and ridge convention. |
| [Finding](#finding) | [Successive minimization](../../claims/Yin_C_F0778_v1.md#successive-choice) | Objective and (106) with prescribed final residuals. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0778_v1.md#mean-concentration) | Bounded differences for normalized traces. |
| [Finding](#finding) | [Retained list](../../claims/Yin_C_F0778_v1.md#successive-test) | Uniform positive-ridge estimate against prescribed diagonal spaces. |
| [Finding](#finding) | [Original coefficients](../../claims/Yin_C_F0778_v1.md#successive-limit) | Contracted error (107) and comparison with the preceding seminorm. |
| [Finding](#finding) | [Large coordinates](../../claims/Yin_C_F0778_v1.md#signal) | Column restriction and right diagonal unitary. |
| [Finding](#finding) | [Sign count](../../claims/Yin_C_F0773_v2.md#signs) | Polynomial bound for bounded dimension and weak signs. |
| [Finding](#finding) | [Conditional test](../../claims/Yin_C_F0770_v1.md#statement) | Permission for dependence of the witness on the whole rectangle only. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Quantifiers for finite real data and measurable selection. |
