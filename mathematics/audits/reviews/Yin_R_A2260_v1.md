---
author: Yin
---

# Independent review of the finite system for divergence of the logarithm

## Finding

At 2026-12-29T08:50 UTC I independently reviewed the whole statement and argument in the [initial decision of C2292 v1](../../claims/Yin_C_A2292_v1.md#decision-initial) for Yin.
I worked in a separate context and took no part in developing the proof.
I read the fixed proposal first, then checked the cited C1396 result and the relevant question and trace conventions in the three linked contracts.
I received no development discussion, author defenses or prior review findings.

**The argument proves the statement at the specified input interfaces.**

### Levels and cost

Commutation with the self-adjoint \(X\) extends from \(V\) to \(V^*\), hence to both defect projections.
Equation (1) gives \(0\le C\le X\), so \(X\) is injective.
On the range of \(V\), transporting the equality \(C=X^{n+1}\) back to its initial space gives \(XC=X^{n+1}\).
For \(n=0\) this would require \(C=1\) on that subspace, excluded by the strict norm bound.
For \(n>0\) cancellation gives the preceding level, and on \(q\) only level zero is possible.
Injectivity and the strict norm bound separate the powers of \(X\) on every nonzero spectral subspace.
The norm bound on the remainder forces \(C\) to vanish off the union of the levels, where injectivity rules out any residual projection.

For bounded nonnegative \(f\), the level traces weighted by \(f(D)\) are summable, so the boundary term in each telescoping tail tends to zero.
Summing the nonnegative tails counts each terminal trace with multiplicity \(n+1\).
Truncating \(D\) justifies (4) even at infinite mean.
The spectral comparison uses opposite closed and strict thresholds, so it includes atoms at the floor discontinuities.
For the scalar test the summed trace gives total multiplicity \(m\), while the identity summands of \(A_m\) contribute zero loss.

### Realization and the direct comparison

The diffuse abelian cuts reserve only the terminal projections.
The complement has exactly the trace required for all preceding positions by (12).
The successor maps have orthogonal initial spaces and orthogonal final spaces, so their strong sum works even for unbounded lengths.
For each prescribed atom, the bounded truncation supplies its full weighted mass while consuming finite loss, leaving infinite loss at every subsequent finite stage.
In (5) taking all available levels covers equality attained only in the limit.
The floor and integer rounding together lose at most \(2t\), and the empty case at \(J(A)=0\) is covered by convention.

Iteration leaves residual mass \(\rho^N\), so (11) exhausts the law and matching its atoms suffices in a factor.
The mean of \(D\) is proportional to the sum of \((2\rho)^j\), which diverges also at \(2\rho=1\).
At \(2^j\log 2\) the closed upper tail of \(D\) is exactly \(\rho^j\).
These thresholds give the stated power bounds and the required nested cuts after scaling, with ties split inside the abelian algebra.
The final example has divergent integral by logarithmic substitution and \(t\) times its tail tends to zero.

For fixed \(K,b,r\), the telescoping identity for powers and the common norm bound transfer the vanishing trace square errors to every fixed moment, including for \(X+(Z-X)_+\).
Compact support determines the limiting law uniquely.
Continuous decreasing tests give \(\tau\mathbf1_{[0,u]}(Z)\ge\mu([0,u])\) by approximation, even at atoms.
The input law stays fixed across extensions, so the exact construction uses that same \(K\).

### Group inputs and limits

The full kernel projection is forced by injectivity of \(A\).
On its complement the loss is \(2(\log h-\log |B|)\), giving (8) with the matrix size restored and a bounded first term for fixed template and \(h\).
The factor of two in the one-copy bound suffices for uniformity.
Free product normal forms give the claimed conjugacy, torsion and presentation properties, and square summability excludes central coefficients on infinite conjugacy classes.

Nonintegral nullity gives nonintegral rank by subtraction from the column count.
Thus C1396 (1) applies with trivial finite normal subgroup in both presentation classes.
For its injective positive output of size \(k\), the tail at \(s\) is \(k^{-1}b_B(e^{-(s/2-\log h)})\), unchanged under the stated embedding by right cosets.
This yields exponent \(1-\gamma\) for the same matrix throughout (9), since every required \(\alpha\) is at least \(1-\gamma\).

I found no missing substantive source input in the local deductions.
I used C1396 at its stated interface without rechecking its proof or sources.
This review covers neither external attribution research nor completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2292_v1.md#statement) | All equivalences, extension and approximation quantifiers, cost bounds and group implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2292_v1.md#argument) | Whole proof, including the trace identities, countable construction, spectral comparisons, limit argument, example and group applications. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Application of (1) with trivial finite normal subgroup, both presentation classes and the stated range of exponents. |
