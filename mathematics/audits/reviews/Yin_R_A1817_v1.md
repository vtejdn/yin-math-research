---
author: Yin
---

# Orbit sums with periodic coefficients

## Finding

On 2026-12-25T03:46 UTC I independently checked both estimates in [C1854 v1](../../claims/Yin_C_A1854_v1.md#decision-initial) as submitted at 03:44 UTC.
I had no role in the proof's development.
I read the submission and the invoked portions of C1826 and C1790 in isolation, without development discussions, defenses or prior findings on the submission.
Both estimates pass at their stated scope.

Common multiples give closure under differences, torsion-freeness gives purity, and commutation with \(\alpha^{\pm1}\) gives invariance.
For \(v\in P_1\setminus K\) the roots of the cyclic minimal polynomial have multiplicity at most two, and \(z^b-1\) has simple roots.
Thus the squared annihilation test is exactly divisibility by \(m(v)\), unchanged along the orbit.
The displacement at step \(m(v)\) is nonzero and fixed by \(\alpha^{m(v)}\).

I checked the dimension argument of C1826, including its first moment estimate for roots of unity.
The nonzero integer discriminant bounds the sum of logarithmic distances from below after scaling, and the power series over all pairs bounds the squared first moment after subtracting the diagonal.
For \(r+1\) roots chosen with pairwise quotients of sufficiently large degree, averaging over common embeddings gives a Gram matrix with diagonal one and off-diagonal moduli below \(1/(2r)\).
It is positive definite, contradicting rational dependence.
The discarded quotients have bounded degree and form a finite set depending only on \(r\).
At most \(r\) root evaluations distinguish the evaluation tuples on the intersection with the label span, and each has boundedly many values on hits.
Equality of tuples means congruence of times modulo \(m(v)\), also for negative times.
No coefficient box is needed.
On periodic orbits this bounds the number of distinct hits from above, including the singleton orbit at zero.

For \(m(v)\le n\), write \(e\) for the exponent of \(p\) in the least common multiple \(M\) of the basis periods.
The test with \(M/p^j\) succeeds exactly when the exponent of \(p\) in \(m(v)\) is at most \(e-j\).
The intersection of the successful test subspaces recovers every test by containment.
It retains a nonzero vector, so at most \(r-1\) strict drops suffice.
There are at most \(r\log_2 n\) tests, giving the asserted count even in rank one or for \(M=1\).
An empty set of vectors contributes nothing.

For \(m>n\) the backward times at each output are distinct modulo \(m\), giving bounded multiplicity, and summation counts each input \(n\) times.
For \(m\le n\) a periodic difference \(d\) between two frequencies at the same \(m,\chi\) satisfies \(\alpha^{lm}d-d=l(\alpha^m-I)d\).
Taking \(l\) a period forces equal displacements.
The full fiber of the displacement is a translate of \(\ker(\alpha^m-I)\).
The circle extension argument separates every nonzero class modulo this kernel, so averaging over its annihilator after modulation gives precisely the claimed sup-norm contraction.
The fiber can contain smaller periods.
Projection onto exact period \(m\) commutes with the action and recovers the required part of the sum in \(L^2\).
Before projection the multiplier \(\sum_{j=0}^{l-1}e_{ju}\) has squared norm \(l\) since the multiples of \(u\) are distinct.
For a fixed residue the shifted input cosets remain disjoint, and the backward bound allows at most \(C_r\) residues at each output.
Cauchy–Schwarz therefore costs only \(C_r\) as the residue lengths sum to \(n\).
The sums for distinct periods are orthogonal, and the right side controls the input squared norm by Parseval when finite.
This proves (1) for the full \(L^2\) support, including \(n=1\).

For (2), normalization gives the upper bound \(\log q\) and C1790 (4) gives an exponential lower tail for the logarithm when \(q\ge2\).
Its circle argument applies to the distinct labels of the combined polynomial, since \(a\notin K\).
The derivative step removes one frequency while retaining a normalized coefficient of modulus at least \(1/2\), and the number of monotonicity intervals cancels the frequency span in the derivative threshold.
A single term gives a constant logarithm.
Applying the same estimate to a nonzero summand excludes simultaneous zeros almost surely.
Purity makes the phase independent of the periodic labels by character integration and keeps all cosets \(ja+K\) distinct.
The phase series is valid also at equal moduli by square summability and almost everywhere radial convergence.
If one summand vanishes, only the constant phase coefficient remains.
Each coefficient depends only on the periodic labels in \(\Lambda\), so multiplication by \(e_{ja}\) places it in exactly the indicated coset and preserves the label restriction.
For \(j\ne0\) taking the real part of the logarithm series divides the coefficient bound by two.
The resulting squared bounds \(1/(4j^2)\) are summable, and invariant Fourier coefficients vanish on these infinite orbits.
For the zero phase term C1790 (7) counts frequencies before centering.
Centering cancels whole cycles, leaving squared norm at most \(n\) for each character.
The bound on periodic hits survives Fourier truncation, and the centered sum is continuous in \(L^2\) for fixed \(n\).
The two parts therefore give (2).

The cited local arguments supply all substantive inputs used here.
I found no missing source at this scope.
Other conclusions and historical comparisons in the prerequisites and completion of the surrounding Task lie outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1854_v1.md#statement) | Both subgroup assertions and estimates (1) and (2) for the stated supports, coefficients and parameters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1854_v1.md#argument) | Whole proof through the periodic and moving parts of the conditional logarithm. |
| [Finding](#finding) | [C1826](../../claims/Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | First moment (2) and periodic coordinates through the uniform residue and periodic hit bounds. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) and centered orbit estimate (7) at the uses in (2). |
