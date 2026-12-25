---
author: Yin
---

# Uniform spectral comparison under short central relations

## Finding

At 2026-12-25T00:01 UTC an isolated agent for Yin independently checked the full [proposal of 24 December 2026 at 23:59 UTC](../../claims/Yin_C_A1807_v1.md#decision-initial), including both sharpness examples.
The reviewer had no role in the proof and received the fixed proposal and its mathematical inputs without development discussions, defenses or prior findings on the proposal.
The argument proves all stated estimates and equality of the Brown atoms.
No correction is needed.

### Dependence of the constants

The regular representation restricted to the generated subgroup is a sum of copies of its regular representation on right cosets, with the identity vector in the subgroup copy.
Consequently the polynomial pivot tests and inverse approximations of C1746 preserve the domain and singular laws in the ambient group.
The generated central subgroup is free abelian of finite rank, so its dual maps onto a connected compact group of phases, possibly a point.
C1746 gives almost everywhere defined fibers, Haar averaging and equal input kernel masses \(e=n-\operatorname{rank}X_i\) for \(n\) columns beyond an expression-dependent threshold.
Only finiteness at each evaluation is needed from its logarithmic moment estimate.

Factoring out one character in (4) preserves the modulus.
If the remaining exponents \(u_j\) have maximum norm at most \(D\), then \(\|\sum_j m_j u_j\|_\infty\le D\|m\|_1\).
Thus the image groups meet the hypothesis of C1803 at \(N=\lfloor R/D\rfloor\ge2\).
The length-two tests identify the same coefficient sums, whose largest modulus is positive by nonvanishing of the restrictions.
Its logarithm cancels even if that modulus tends to zero.
A single term gives identical means directly.
Since \(1/N\le 2D/R\), fixed support suffices for (4).

On every defined fiber \(Y=X^*X+sI\ge sI\), so C1806 (2) applies with the same polynomials for every \(s>0\) and every coefficient tuple.
The phase substitution preserves finite Laurent support and the two restrictions are positive almost everywhere.
In \(J_s\) the coefficients of their logarithms are \(\pm1/(4D')\), and the correction is \(\tfrac12\log B\).
C1804 (2) applies after extension by one because the normalized correction exceeds \(a\) exactly when \(B>(C')^{2a-1}\) for \(C'>1\).
The threshold is a free real parameter and the correction vanishes if \(C'=1\).
This gives a common bound for all \(s\).
For \(v>0\) and \(0<s\le1\), the integrand \(\tfrac12\log(v^2+s)\) lies between \(\log v\) and \(\log^+v+\tfrac12\log2\).
Subtracting \((e/2)\log s\) on each side therefore permits dominated convergence separately, with the same comparison constant in the limit.

### Distribution functions and Brown measures

For a normalized threshold \(a\in[0,1]\), C1805 compares the fiber singular mass of \([0,t]\) with \(na\) by using \(\cos(\pi na/b)\) for fixed \(b>n\).
The domain test and extension by zero preserve the semialgebraic family of strict comparisons, so C1804 (2) applies uniformly including \(t=0\).
Complements and monotone limits preserve the bound.
For a real spectral value \(v\), \(1+(v-x)/(1+(v-x)^2)\) lies in \([1/2,3/2]\) and exceeds one exactly when \(v>x\).
The auxiliary inverse exists for selfadjoint evaluations, and the same expression works for every real \(x\).

For square size \(n\), the positive logarithmic moment allows application of Haagerup and Schultz to the tracial state \(\mathrm t/n\).
Multiplying the potential and probability by \(n\) restores the claimed normalization.
The shift \(X-zI\) has unchanged domain and a comparison constant independent of \(z\).
Local integrability gives simultaneous finiteness almost everywhere, where no kernel mass contributes and (1) controls the full potential difference.
The distributional identity then gives (3) with the factor \(1/(2\pi)\).
The test at \(z_0\) is constant near the center and vanishes outside the unit disk about it.
On the intervening annulus its Laplacian is \(\psi''(\log r/L)/(L^2r^2)\), giving the stated norm by radial integration.
The tests converge boundedly to the singleton indicator, proving equality of its masses for every center.

### Lower bounds and sources

The first nonzero relation of the power marking has maximum norm \(N\).
In C1799 v2 the independent mean is \(\log(N+1)\), while the substituted polynomial after clearing the monomial has leading coefficient of modulus \(N\) and no root outside the closed unit disk.
The [circle mean formula](../literature/Den09/Yin_U001.md#mahler-measure) allows boundary roots.
Both zero sets are null, so the gap \(\log(1+1/N)\) persists in the limit of the regularized differences.
Varying \(N\) changes the scalars within a fixed expression, as permitted by the uniform claim.
The second example takes values in \([4,12]\).
For \(N=4j+1\) the joint positive event on the curve has probability \((j+1/2)/N\) by counting the \(2j+1\) intervals of length \(1/2\) in the lifted coordinate.
The two sign marginals are fair, so the excess over the independent equal-sign probability is \(2((j+1/2)/N-1/4)=1/(2N)\).
Complementation gives the same absolute gap on \([0,8]\).

The cited inputs suffice at their recorded scopes.
The review checked the invoked arguments and interfaces of the proved Claims and used the recorded source statements, including Haagerup and Schultz, Theorem 2.7, author edition pp. 7–8.
It did not re-audit the external proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1807_v1.md#statement) | All markings and scalar inputs, domain and rank, (1)–(3), real half-lines, equality of atoms and sharpness of (1)–(2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1807_v1.md#argument) | Entire proof from subgroup restriction through (4), uniform regularization and its limit, spectral tests, Brown potentials and both examples. |
| [Finding](#finding) | [C1746](../../claims/Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Domain and rank tests, averaging and positive-spectrum logarithmic integrability. |
| [Finding](#finding) | [C1803](../../claims/Yin_C_A1803_v1.md#decision-reviewed-conditional-drift) | Mean comparison in (1) after translating and grouping the exponent list. |
| [Finding](#finding) | [C1804](../../claims/Yin_C_A1804_v1.md#decision-reviewed-sign-comparison) | Estimate (2) for both normalized functions and the joint sign count. |
| [Finding](#finding) | [C1805](../../claims/Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Strict comparisons of closed singular half-line masses including zero. |
| [Finding](#finding) | [C1806](../../claims/Yin_C_A1806_v1.md#decision-reviewed-free-comparison) | Formula (2) on every defined regularized Gram fiber, uniform in its parameters. |
| [Finding](#finding) | [C1799 v2](../../claims/Yin_C_A1799_v2.md#decision-reviewed-sharp-mahler) | Two exact means for the three-term Laurent example. |
| [Finding](#finding) | [HS07 U2](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 for the full potential and its Laplacian with the trace rescaled. |
