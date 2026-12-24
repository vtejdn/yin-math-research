---
author: Yin
---
# Independent review of the variational formula for sampled nullity on a free product

## Finding

At 2026-12-24T12:52 UTC I found the full [C1659 proposal](../../claims/Yin_C_A1659_v1.md#decision-initial) of 2026-12-24T12:50 UTC correct.
I reviewed it for Yin as an isolated agent with no role in the proof's development.
I read the fixed statement and argument and checked their mathematical prerequisites at the scopes used, without proposer discussion, defenses or prior findings on this submission.

### The two probabilities

For \(x_n\downarrow x<1\), the common uniform marks give decreasing range projections \(Q_{x_n}\) whose limit dominates \(Q_x\).
Normality of the stationary trace and continuity of \(r_P\) make the difference have trace zero, so faithfulness gives equality almost surely.
Omission of the root at \(x_1<1\) preserves this equality and the joint law of all other marks.
Consequently membership of the projected root in the decreasing spans converges to membership at \(x\).
For \(x<y<z\) the supporting slope \(h_P(y)\) lies between the secant slopes on \([x,y]\) and \([y,z]\).
Taking \(y\downarrow x\) and then \(z\downarrow x\) identifies the right derivative even at zero.

On the target space of \(P\), the adjoint of the restricted map \(P D_x\) has kernel \(P\wedge(1-D_x)\).
Its trace is \(f_{1-P}(1-x)\), giving the stated difference by polar decomposition.
The residual of \((1-P)\delta_o\) against the span of the other omitted columns lies in \(1-P\), vanishes on those omitted coordinates and has root coordinate equal to its squared norm.
It can be normalized precisely when the column is outside the closed span.
This proves the event complement and hence the left derivative formula, including at one.
For \(P=0\) the two probabilities are one and \(f_P(x)=x\), while for \(P=1\) all three quantities vanish.

### The maximum and the joint law

Positivity identifies the nullity in C1658 with \(f(q)\) under the unnormalized restricted trace.
For the branch probabilities \(a,b\) of C1658, \(b=h_2(qa)\) is a supporting slope of \(f_2\) at \(qa\).
Thus the trace identity gives \(f(q)=f_1(qb)-f_2^*(b)\), one value of the maximized expression.
This use of the supporting inequality also works for support trace one.
Conversely, at a maximizer \(v\), the increment of \(f_2^*\) from \(v\) to \(w\) dominates the increment of \(f_1\) from \(qv\) to \(qw\), hence dominates \(qu(w-v)\).
A supporting slope of \(f_2\) at \(qu\) realizes the restricted double conjugate, proving (3) without assuming an interior maximizer or differentiability.

For \(qu_j>0\) the left derivative is at most the chosen supporting slope \(u_i\).
At \(qu_j=0\) an exact relation would require \(R_i\delta_g=0\), impossible since its squared norm is the positive support trace.
Thus the extra coin has a valid parameter, and probability one for the exact event forces \(u_i=1\).
The complement test is measurable by approximation with finite rational complex combinations.

In the [coset tree](../../claims/Yin_C_A1653_v1.md#ordering-by-removal-times), each directed output on a finite connected set of vertices uses only the component behind it and its own coin.
Induction on the number of vertices in that component gives the required marginal, with independent incoming bits from disjoint branches independent of all incident site bits.
Deleting a leaf replaces its output toward the remaining set by a boundary input of exactly that law, independent of the retained primitive variables.
Any two finite connected sets lie in a larger finite connected set, so leaf deletion gives consistent laws on every finite collection of coordinates.
The countable joint law recovers the entire incident law at each vertex by its finite marginals, even at infinite degree.
Countability permits imposing all the rules simultaneously.
Right translation preserves the coset operators and carries each finite law to the corresponding translated law.
The two ends of a single edge use disjoint inputs and omit the shared site bit, proving \(\mathrm t(S)=quv\).

### Dimension and endpoints

On a type \(i\) coset every nonzero coordinate of a kernel vector supported on \(D_i\) forces the corresponding outgoing bit to be one.
Thus restriction to \(S\) preserves the whole kernel there.
The orthogonal sum over cosets and the product law of \(D_i\) on the root coset give trace \(f_i(qu_j)\) without any assumption of independence across cosets.
The [stationary trace comparison](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) applies on the joint law inside the corner \(S\).
Subtracting its trace from the sum of the two kernel traces gives the value in (3) as a lower bound for \(f(q)\), since the intersection lies in \(Y\wedge(1-R)\).

Swapping the factors gives the other maximum.
The \(1\)-Lipschitz bound in \(q\) is uniform in the optimizing variable, so both maxima satisfy the same bound as \(f\).
At zero both sides vanish.
At one a support of trace one is the identity.
Otherwise the derivative ordering for \(\Phi_{p_1}\) and \(\Phi_{1-p_2}\) makes their difference monotone, with endpoint values \(0\) and \(1-p_1-p_2\).
The intersection dimension gives the matching lower bound, including \(p_1+p_2=1\).

The cited project arguments supply the substantive inputs used here.
I found no missing proof dependency or source needed for these deductions.
This finding covers the stated factor setting and its boundary cases, without assessing Task completion or priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1659_v1.md#statement) | Both derivative identities for arbitrary group projections, both maxima for nonzero factor supports and all sampling parameters, including full sampling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1659_v1.md#argument) | Whole proof, including conditioning, duality, supporting slopes, the consistent stationary law, kernel preservation, dimension bounds and endpoints. |
| [Finding](#finding) | [C1657](../../claims/Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Rank continuity, supporting inequalities on the closed interval, Lipschitz bounds, the sharp upper bound and the conjugate comparison. |
| [Finding](#finding) | [C1658](../../claims/Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Positive factor operators, coset tree, branch probabilities and exact trace identity (2) for interior sampling. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Faithful normal expected root trace, polar decomposition and dimension comparisons for jointly stationary random spaces. |
