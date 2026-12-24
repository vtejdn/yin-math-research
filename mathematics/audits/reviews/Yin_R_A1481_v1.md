---
author: Yin
---
# Independent review of the additive degree bound for signed pairs

## Finding

On 2026-12-24T00:50 UTC an isolated agent for Yin checked the whole [initial C1522 proposal](../../claims/Yin_C_A1522_v1.md#decision-initial), including the group application.
The reviewer had no part in development and received the fixed proposal, its mathematical prerequisites and the applicable rules without proposer discussion, defenses or earlier findings on this submission.
The argument passes at its stated scope given the [directional test in C1521](../../claims/Yin_C_A1521_v1.md#directional-test).
That test was supplied as a premise at its [initial decision](../../claims/Yin_C_A1521_v1.md#decision-initial) and requires separate justification before unconditional adoption.
This review checks the use of the other prerequisites at their invoked scope and makes no Task completion finding.

### Rank and compression

Boundedness gives compactly supported marginal Brown laws, and (1) excludes atoms even at the test points.
Outside the zero set of a nonzero coefficient in the first variables, a nonzero polynomial has only finitely many roots in the last variable.
Induction thus gives the hypothesis of [C1512](../../claims/Yin_C_A1512_v1.md#statement) for both product laws, proving (2).
Rank zero forces every scalar evaluation to vanish and hence every coefficient to vanish.

For positive rank put \(f=VV^*\).
The upper bound in C1512 applies to \(B(u)\) even though \(u\) already occurs in the coefficients, since it is central.
The rank of \(A^*AA^*=|A|^3V^*\) is \(\rho\), and every \(B(z)\) factors through \(A^*\).
Thus \(B=eBf\) has maximum rank \(\rho\).
In every shifted section, right multiplication by the direct sum of copies of \(V\) leaves the output Gram operator unchanged because the section vanishes off the sum of the \(f\) corners.
This proves equality of positive singular laws with inherited trace.

The shifts use a second independent Haar tuple.
Binomial expansion at Gaussian integer centers preserves integrality over \(H\times\mathbb Z^{2b}\), including directions with zero components.
Iterating [cyclic permanence](../../claims/Yin_C_A1515_v1.md#integrality-of-the-sections) and [realification](../../claims/Yin_C_A1518_v1.md#argument) gives a nonnegative omitted logarithm for every rectangular section.
The corner polynomial retains the degree bounds and has full generic rank, so C1521 applies with \(h=\rho\) and \(l=0\), including constant polynomials.
The finite lower bound on the full logarithm of \(|A|(V^*P(T)e)|A|\) and boundedness make all three logarithms finite by multiplicativity.
The [compression comparison](../../claims/Yin_C_A1513_v1.md#compression-to-the-tested-rank) on the first \(\rho\) units of singular mass now covers exactly the positive mass of \(P(T)\).
This gives (3) since \(\|A\|\le L\).

A full minor needs only the second Haar tuple and gives (4) by the same comparison.
For integral coefficients the division ring argument works because a product of interval laws gives a real maximizing point.
Lower semicontinuity then forces rational ranks, integral by elimination and bounded above by \(\rho\), to attain \(\rho\).
An invertible submatrix over the division ring stays invertible in the affiliated algebra.

### Permutations and group inputs

Word lifts need only represent the free generators by permutations.
With traces divided by \(k_n\), moments of either Gram matrix converge by the word trace assumption and tensor independence, and the uniform norm bounds give weak convergence.
If the input has \(k\) columns, the normalized mass is \(k\).
At \(u\), the word lifts have norm bound \(L\) after summing the monomials, so integrality bounds the mass of \((0,\epsilon]\) by \(k\log L/|\log\epsilon|\) for \(0<\epsilon<1\).
Taking continuity thresholds down to zero therefore gives convergence of the kernel masses \(k-\rho_n\) to \(k-\rho\).
By (2) these are also the kernel masses at \(T\).
The ordinary full minor has size \(k_n\rho_n\) when the rank is positive, so division by \(k_n\) gives the bound \(-\rho_n C\).
Zero models satisfy it directly.
Subtracting the converging kernel contribution from the continuous clipped integral preserves this lower bound in the limit.
Monotone convergence after subtraction from a common upper bound removes the cutoff.

For the signed pairs, [C1510](../../claims/Yin_C_A1510_v1.md#statement) identifies rectangle masses by meets, which are products in the separate factors.
The [C1517 tests](../../claims/Yin_C_A1517_v1.md#statement) give (1) by the [Brown potential formula](../literature/HS07/Yin_U002.md#hs07-u002), with cost \(\log 2\) for each pair.
The respective conditions on \(H\) in (3) and (4) remain in force.
Right cosets preserve the regular singular laws under ambient inclusion.

### Sources

The [HS07 multiplicativity statement](../literature/HS07/Yin_U001.md#affiliated-logarithms), Proposition 2.5 on p. 7, applies after normalizing the corner trace and scaling the logarithm back by \(\rho\).
The [BS15 criterion](../literature/BS15/Yin_U001.md#bs15-u001), Proposition 3.4 and Remark 3.6 on pp. 7–8, applies to the countable subgroup generated by the support.
For attribution, kernel convergence at \(u\) is the case of [BS15, Proposition 4.1](../../literature/pdf/BS15.pdf#page=9) for the coordinate function in \(C([0,L])\) and the singular laws divided by \(k\).
These traces have nonnegative omitted logarithm, a condition preserved at the limit by [Proposition 2.6](../../literature/pdf/BS15.pdf#page=5).
The proposal proves kernel convergence directly.
[Schick's Theorem 1.21](../../literature/pdf/Sch01--arxiv-v2.pdf#page=6) matches the cyclic step by applying the positive formulation to \(X^*X\), doubling the omitted logarithm.
The subgroup is normal with cyclic quotient as required by the [erratum](../../literature/pdf/Sch01--arxiv-v2.pdf#page=27).
These source checks cover identification and applicability without a new audit of the papers' proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1522_v1.md#statement) | All rank and logarithm bounds, division ring and permutation hypotheses, signed pairs and ambient inclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1522_v1.md#argument) | Whole deduction, including the common corner, section integrality, compression, approximation limits and cited interfaces, with C1521 taken as a premise. |
| [Finding](#finding) | [Directional test](../../claims/Yin_C_A1521_v1.md#directional-test) | Applicability of (3)–(5) to the corner and full minors only. |
