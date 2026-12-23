---
author: Yin
---
# One-sided holonomic quotients in the ambient rank closure

## Finding

At 2026-12-23T07:30 UTC an isolated agent for Yin independently checked the full [submission through its initial decision](../../claims/Yin_C_A1373_v1.md#decision-initial) of 2026-12-23T07:28 UTC.
The reviewer had no part in development and received the fixed submission, the applicable rules and access to the necessary inputs without prior findings on this submission or proposer discussion.
I checked both directions of (2), the auxiliary estimates and all stated applications against the indicated cyclic actions and affiliated operators.
The mathematical argument passes at this scope.

### Uniformity in the polynomial

On eventual sequences the forward shift is invertible and semilinear.
A first dependence between consecutive shifts must involve both endpoints, since removing the first shift and shifting back would give a shorter dependence.
The endpoints therefore generate both directions of the shift span.
Order zero in (1) gives a polynomial series, and a nonrational series has no nonzero polynomial multiple with zero tail.
Minimality for \(g=cf\) forces the shift span of each nonzero \(Pg\) to equal that of \(g\), since it is contained there and \(Pc\ne0\).
Thus the two lists of \(r\) shifts really are bases, certifying the nonvanishing determinant over \(\mathbb C(n)\) independently of the values of the sequence at individual indices.
For \(n\ge n_0+m\) every backward step has a nonzero denominator and the starting vector cannot vanish without forcing a zero tail.
Clearing all \(m\) factors gives determinant degree at most \(rDm\), so the total number of starts is bounded by \(n_0+m+rDm\), including overlapping runs and allowing \(m=0\).
This provides the same constant in (3) for every polynomial tested in every section.

### Trace and finite sections

In the [cyclic fiber convention](../../claims/Yin_C_A0547_v1.md#vectors-vanishing-on-a-set-of-indices), write \(S\) for the upward shift, acting on each output when necessary.
The generator formulas give \(T_{h^i x}=S^{-i}T_x S^i\), an identity of measurable operator fields preserved under bounded weak limits.
Consequently \(L_i(x)=S^i L_0(h^i x)\).
The closed spans are measurable by finite approximation, have dense union in the closed range and have zero intersection by the future support condition.
Summing the nonnegative diagonal contributions at zero and using invariance therefore counts all diagonal entries of the projection onto \(L_0\) in expectation, with the sum over outputs unnormalized.
Output restriction annihilates \(K_N\), so the image of the section has dimension at most \(\dim(K_0\ominus K_N)\).
This verifies the direction and normalization of (4).

### The two rank bounds

Restriction of a representation witnessing failure of a finite relative test preserves the absence of \(h\)-fixed vectors.
The countably many labels in the approximants together with \(h\) suffice by [trace and support preservation on subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The [half-circle instance of (8)](../../claims/Yin_C_A0547_v1.md#asymptotically-invariant-functions-on-the-circle) supplies both conditional balance and small boundary.
The [rank estimate (9)](../../claims/Yin_C_A0547_v1.md#commutators-in-rank) applies to the fixed \(u\in E_G\), including unbounded \(u\), since replacing an approximant by \(u\) costs at most twice its rank error.
The [crossed-product trace and rank inequalities](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) also justify evaluating the cyclic column rank in the full product.
Removal of the affiliated unit \(b(h)\) and the invertible row operation give rows \(Q\) and \(-[D,u]\), proving (6).

Only the bounded original column enters (4).
The hypothesis \(b_0\ne0\) gives the separate inverse in \(\mathbb C[z]/(z^N)\) used in (7), with no convergence assumption on \(g\).
Every run counted wholly inside the section tests actual coefficients of \(Pg\).
More than \(C(m+1)\) starts force injectivity on the specified discarded inputs by (3), and their dimension adds because these inputs lie in the first component's kernel.
The conditional loss from demanding an entire run is bounded in \(L^1\) by \(\binom r2\Pr(D\triangle hD)\), including zero loss for \(r=1\).
For all sufficiently large fixed \(j\) the two conditional probabilities exceed \(1/3\) together with probability at least \(3/4\).
The unitary averages in C547 converge in \(L^2\) by telescoping on differences and taking their closed span.
Applying this separately at lengths \(N\) and \(m\) leaves joint probability at least \(1/2\) for the stated count thresholds, since only \(r-1\) terminal starts are omitted.
As \(C\alpha<1/8\), the first threshold eventually exceeds \(C(m+1)\).
The expected extra dimension is at least \(m/8\) over the unconditional first rank \(N\Pr(Q)\).
Letting \(N\) grow at each such \(j\) yields \(\operatorname{rk}[D_j,u]\ge\alpha/8\), contradicting (5) without any uniform ergodic rate.

### Converse and applications

Clearing a rational denominator gives equality of all Fourier coefficients of bounded functions, hence almost everywhere equality, and each nonzero polynomial in \(h\) has full support and its inverse in the regular closure.
Nonzero rational factors preserve both sides of the test as an equivalence, allowing a Laurent germ if a factor has a pole at zero.
Reversing the generator preserves its subgroup and the test in the reversed coordinate.
For the algebraic branch, the monic equation bounds \(A_dw\) uniformly, removes poles and confines each connected radial cluster set to a finite set.
Dominated convergence gives the claimed coefficients and the finite extension is closed under differentiation by separability.
At each fixed coefficient shift the falling factorials of distinct derivative orders have distinct degrees, so the resulting recurrence is nonzero after stripping empty endpoints.
Undoing \(A_d\) is legitimate off finitely many boundary zeros.
The same independence of falling factorials rules out a nonzero polynomial multiple of the exponential with zero tail.
The test imposes no conclusion on an arbitrary measurable multiplier without the series hypotheses.

### Source completeness and limits

The cited C547 inputs match the group, trace and relative-property hypotheses, and [C548 (3)](../../claims/Yin_C_A0548_v1.md#statement) is a comparison under additional phase assumptions.
The initial submission gives local proofs of the established implications from algebraicity to differential finiteness and from differential finiteness to P-recursiveness without a checked source locator for those implications.
This attribution remains to be supplied separately and leaves no missing mathematical premise.
I checked the cited project interfaces and the local derivations without re-auditing unrelated conclusions of the earlier claims, reproducing the literature searches or assessing novelty or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1373_v1.md#statement) | All hypotheses and both directions of (2), boundary identification, rational factors, inversion and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1373_v1.md#argument) | Whole proof through the initial decision, including (3)–(7), the countable reduction, limits, applications and comparison. |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Applicability of the cyclic fibers, conditional estimates (8), mean ergodic argument and rank commutators (9). |
