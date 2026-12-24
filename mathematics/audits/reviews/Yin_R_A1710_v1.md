---
author: Yin
---

# Independent review of lower estimates for singular counts under changes of coefficients

## Finding

At 2026-12-24T19:23 UTC I found the full [C1750 proposal](../../claims/Yin_C_A1750_v1.md#decision-initial) of 2026-12-24T19:22 mathematically sound, including the compact and holomorphic assertions.
I reviewed it for Yin as a separate agent with no role in its development.
I read the fixed proposal and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the submission.
This review covers the conversion itself and makes no assessment of any application to a Task.

### Spectral comparison and the converse construction

For each fixed index the norm comparison takes place in one matrix space.
On the spectral space above \(t+d(u,v)\) at \(v\), the strict norm inequality for every nonzero vector survives subtraction of the perturbation at \(u\).
Projection onto the space above \(t\) at \(u\) is therefore injective on the first space, and polar decomposition gives the trace inequality even for \(t=0\).
No uniform spectral gap is needed.
The summed trace gives total mass \(n\) for each index.
Since \(0<h_{\mathcal F}\le1\), rounding \(N\) up to a positive integer is harmless even if the original exponent in (2) is nonintegral.
Rounding \(\alpha\) down to a positive rational suffices up to threshold one, and \(C\ge n\) covers all larger thresholds.
Each term of (3) is now bounded above by every required count and continuous in \((u,t)\) for fixed \(v\).
The supremum is finite, lower semicontinuous and definable by upper bounds and arbitrary positive approximation, with equality at zero from \(v=u\).

### Uniformity at zero

Quantifier-free tests for all level sets supply a sign list because membership in each level is determined by the signs of its constituent polynomials.
For any determining list and \(a>0\), imposing \(h_{\mathcal F}\ge a\) leaves a bounded finite union of closed sign conditions at each rank, including the zero branches.
For the distance weight the lower ranks form a closed set by the finite range and lower semicontinuity.
At rank \(r_0\) the cutoff keeps limits away from that set, and lower semicontinuity excludes a higher rank at a limit.
When the lower set is empty only the norm cutoff remains.
On every compact constant-rank set this weight has positive infimum.

On each retained compact rank set a sequence of deficits bounded away from zero at thresholds tending to zero would contradict joint lower semicontinuity at a subsequential limit.
The remaining weighted deficit is at most \(na\), so the bounded semialgebraic supremum tends to zero.
In [C1745](../../claims/Yin_C_A1745_v1.md#two-choices-of-weight) the polynomial vanishing on the graph, after division by the common threshold power, gives \(b(t)^\ell=O(t)\) for some \(\ell\ge1\).
Boundedness extends the power estimate to threshold one, including an identically zero deficit.
Dividing once by the weight gives \(N=1\), and for the distance weight only the constant changes with the compact set.

### Effectivity and sources

I found the cited sources sufficient at the invoked scope.
Coste's elimination applies with real constants as free parameters and with algebraic constants specified by rational isolating data for the effective assertion.
It gives the finite rank image, integral sign tests after clearing denominators and decidable searches for the asserted constants and exponents, including a positive weight bound on a supplied effective compact set.
These searches use the given semialgebraic witnesses.

For one index the hypotheses of [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) match the bounded rectangular polynomial and trace convention.
Its injective evaluation estimate on each irreducible component forces the dense rank bound on the component by the Hilbert function ratio.
Thus each common sublevel is complex algebraic.
Noetherianity gives finite equations, so the search over simultaneous degree and number bounds terminates.
Testing exact equality with the sublevel uses real and imaginary parts and a universal parameter quantifier.
Successive projections and algebraic samples preserve nonempty fibers, giving algebraic coefficients.
The combined zero patterns recover membership in every rank sublevel and hence the rank.
I used the recorded source inspections for elimination and Noetherianity without re-auditing their original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1750_v1.md#statement) | Both directions, arbitrary determining lists, compact sets, effectivity and holomorphic zero tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1750_v1.md#argument) | Full spectral, compactness, power and elimination arguments. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | One-variable estimate for the weighted deficit. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of rank sublevels for a single matrix polynomial. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | First-order real elimination and preservation of rational coefficients. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity of a finite polynomial algebra over the complex numbers. |
