---
author: Yin
---

# Uniform finite subsystems and one lift for all exponents

## Finding

At 2026-12-27T20:19 UTC I independently reviewed for Yin the entire statement and argument selected in [C2130 v1, initial decision](../../claims/Yin_C_A2130_v1.md#decision-initial).
I was a separate agent with no part in developing the proof.
I formed my mathematical judgment from the fixed text, the relevant Task contracts, the source and the needed mathematical inputs before checking the selected decisions and their descriptions of the review coverage for the four supporting Claims.
I used no development discussion, prior verdict on C2130 or other agent's review file.
My conclusion is that the proof establishes all the stated assertions at their given quantifiers.

### Free groups and the dimension argument

For each signed generator, the ratio of the repelling coordinate to the attracting coordinate is bounded on the complement of the repelling interval and contracts by \(a^{-2}\).
Finitely many such bounds suffice for any one finite rank.
In a cyclically reduced word the first letter's attracting interval misses the last letter's repelling interval, including for a word of length one.
Applying the letters from the right therefore gives strict inclusion back into the starting interval.
The corresponding interval for the inverse word is disjoint.
The two fixed lines and strict inclusion exclude a scalar matrix, so the two real eigenvalues of product one have distinct magnitudes.
Conjugating back proves faithfulness and the absolute trace condition.
All subsequent bounds are independent of the chosen matrices and rank.

For a hyperbolic base the eigenvalues of \(\eta M\) are \(\lambda,\lambda^{-1}\), so the stated \(Q\) is the projection onto the first eigenspace along the second.
The sign of \(M^t\) relative to \((\eta M)^t\) is determined by parity even for negative integers, and \(t=0\) gives the identity.
At the identity base the separate rule is exact.
Induction over the operations, including reuse of outputs, now has two consequences for the correctly specialized fiber.
Every group solution belongs to it, and every real point in it gives the same outputs as the polynomial calculation using adjugates, since all the intermediate determinants are one.
The latter implication needs no group membership.
Requiring a restricted power base can exclude other real points without affecting either conclusion.

I checked [Loi's definitions on pp. 951–953](../../literature/pdf/Loi95.pdf#page=2) and [Theorem 1.5(I) on p. 953](../../literature/pdf/Loi95.pdf#page=4) against the cited source unit.
The auxiliary real coordinates put each product inside an exponential into its own slot, and sign tests and finite alternatives require only existential coordinates and polynomial equations.
There is no integer predicate.
With the old and new parameters first, fixing them in a cell leaves graphs or open interval bundles over the remaining base, starting at a point or the empty set.
Each nonempty step gives a connected analytic submanifold by the restricted analytic graphs and continuous sections of the intervals.
The cells themselves are admissible families for the next intersection by the same graph and inequality descriptions.
I accept the set theorem at statement and application depth.
I did not review its original proof and find no use of the problematic function assertion in part II.

A piece kept because all the specialized polynomials vanish retains exactly the required group points, even when some ambient points fail a new base restriction.
On a replaced piece a nonzero analytic restriction vanishes on every child.
A child of equal dimension would be open in the parent by the inverse function theorem, contradicting connectedness and analytic continuation.
In particular a replaced point disappears.
Only replacements add parameters along a branch.
The bounded number of input slots and operation patterns, including parity choices, gives a finite list of families at each successive depth, independently of the number of skipped equations.
If \(B\ge1\) bounds all their branching numbers through depth \(4d+1\), at most \(\sum_{j=0}^{4d} B^j\) nodes can be replaced.
Every strict loss of group solutions consumes at least one such node.
This also covers \(d=0\), and a single input as output needs no operation.

### Simultaneous witnesses and lifts

If there were \(N+1\) strict drops, the finitely many triangular tests in (3) would use only a finitely generated subgroup.
Separating the set of diagonal nonidentities together with the identity preserves all the required failures in one free group, and all earlier equations persist by functoriality.
The images involve finitely many basis letters.
Conversely, while the current intersection strictly exceeds the final solution set, a point outside the latter furnishes another cutting equation.
This proves the subsystem assertion even for an uncountable collection.

On the refined events in C2128 the original C2125 lifting property holds and the [cyclic case of C2118 (1)](../../claims/Yin_C_A2118_v1.md#statement) embeds each cyclic subgroup into \(F\) by a section.
Thus every nontrivial projected base has infinite order, uniformly in the chosen base.
For a lifted base \(v\) with nontrivial image, the cyclic centralizer in \(F\) maps injectively since its image contains \(\pi(v)\).
The lifted output and \(v^t\) both belong to that centralizer and have identical images by the assigned site values.
For trivial image the two identity equations force the base and output themselves to be trivial.
This proves the induction for nested powers without prescribing any exponent in the abstract system.

Use the same coefficient variables for all evaluations of a given equation, and the same tuple variables for all tests at each \(x_i\) in (3).
There are at most \((N+1)(N+2)/2\) evaluations, including the diagonal.
Thus the ordinary systems range over a finite list even as the exponents and coefficients vary.
Each fixed system lifts by C2125, and a failure of uniform eventual lifting would give a sequence of failures for one fixed pattern.
The diagonal failures survive on every lift by projection.
This would contradict the free bound with the lifted coefficients.

For the simultaneous lift, the system of all true tests is chosen at the sampled tuple, but equivalence of its selected subsystem is required on \(F^{d'}\), with the coefficient slots still variables.
The free bound gives just this equivalence.
After encoding, only finitely many ordinary extensions of the fixed, possibly infinite, \(E\) occur.
C2129 applies to each with the specified \(c\), the same short word bound and fixed coefficient construction budget.
The resulting tuple satisfies every true test by equivalence over \(F\), and no false test can become true by projection.
Increasing the thresholds for successive integer budgets gives one slowly divergent \(k_n\) under these fixed hypotheses.

### Matrix comparisons and limits of the conclusion

For any fixed word on the extra entries, the number of operations to evaluate it on the initial slots is bounded independently of their exponents.
Consequently any sequence of violations for the same lifts at positive tolerance has a subsequence with a common marked limit for the two markings, with projection still holding at each site.
The free markings meet the convergence hypothesis of C2126 (6) without any requirement that every relation of the limit already hold at each index.
The lower bound in (9) uses convergence of bounded Gram moments for each fixed word matrix, and its upper bound uses (7) for any projecting lift.
These facts supply the common target for uniform comparison, including the projection tests and the rescaling by \(\sqrt t\) for the resolvent supremum.
No choice of a new lift depending on a scalar or a calculated entry enters these steps.
For defined rational expressions (7) and the integer free rank give the ceiling once the error is less than one.
An integral sampled rank then forces equality, precisely the hypothesis of the rationality argument in C2126.

For the integral tests the fixed coefficient budget controls the initial Gram interval and hence the approximation error for the logarithm at \(s=0\).
The derivative difference is bounded by the sum of the rank and resolvent errors, giving the factor \(1+s\) after integration.
The free sign gives the claimed lower bound at finite cutoff.
This gives no bound on the remaining tail.
The conclusions concern the specified groups and tests and leave the general questions in [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open at this scope.

The cited inputs cover the uses above.
I found no missing substantive source for this proof.
I relied on the selected supporting results within their recorded scopes and checked their applications here, without repeating the full audits of their own dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2130_v1.md#statement) | Both uniform bounds, arbitrary systems and constants, simultaneous lift (1) with all exponents and fixed equations, slowly growing budget and all the stated matrix applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2130_v1.md#argument) | Entire proof from the free representation and real families through the branching bound, triangular witnesses, ordinary encodings, free subsystem selection and common marked limits. |
| [Finding](#finding) | [Loi95 U001](../literature/Loi95/Yin_U001.md#loi95-u001) | Definitions 1.1 and 1.4 and Theorem 1.5(I) for analytic cells with parameters first and successive intersections, at statement and application depth. |
| [Finding](#finding) | [C2125](../../claims/Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Eventual lifting of every solution of each fixed ordinary system encoding the triangular witnesses. |
| [Finding](#finding) | [C2128](../../claims/Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Refined simultaneous events retaining C2125 and the section property used for cyclic subgroups. |
| [Finding](#finding) | [C2129](../../claims/Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Exact prescribed coefficients in (1), the infinite order of nontrivial images and the two cases of the power encoding. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Comparisons (1)–(5) from (6)–(9) for projecting tuples with a common marked limit, including uniformity, rationality at equality and the integral cutoff. |
