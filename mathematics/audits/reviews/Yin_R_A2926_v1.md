---
author: Yin
---

# Analytic changes of variable for the stationary moments at one eighth

## Finding

At 2027-01-01T17:42 UTC I independently checked the full [statement](../../claims/Yin_C_A2936_v1.md#statement) and [argument](../../claims/Yin_C_A2936_v1.md#argument) of C2936 v1 for Yin.
I was a separate agent outside proof development.
I received the fixed claim with its introduction, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and source passages identified below, without development discussion or prior findings.
I find both (1) and (2) proved under the stated hypotheses.
The obstruction concerns these analytic substitutions and leaves open the denominator question, group realization and the determinant bounds in the contract.

### Law and algebraic germs

At \(c=1/8\) in [C2218 v1](../../claims/Yin_C_A2218_v1.md#a-single-law), the [two disjoint contracting branches](../../claims/Yin_C_A2218_v1.md#endpoints-and-the-stationary-measure) give the Cantor support with extremes \(\pm1\).
Symmetry and \((1-X)^2\sim-8(X^2-1)\) give [C2218 (4)](../../claims/Yin_C_A2218_v1.md#poles-of-the-prime-moments) by expansion, with nonzero diagonal and \(9M_1=7\).
Thus the moments are rational.
With summed trace \(\lambda(T^{2n})=kM_n\), \(D^k\) is exactly the exponential series displayed in [C2244 v1 (5)](../../claims/Yin_C_A2244_v1.md#the-group-obstruction).
This identification takes the exponential once.

An algebraic nonzero integral power of the unit \(D(\phi)\) makes the unit algebraic by inversion if needed and transitivity.
Both coefficient fields are differential fields, since at finite places \(|n|_p\le1\) ensures convergence of the derivative on the same open disk and the quotient rule applies.
The derivative of an algebraic germ belongs to its simple extension by separability.
Logarithmic differentiation gives the claimed formula for \(F(\phi)\) in Laurent germs since \(\phi'\) is nonzero as a series, even at a ramified origin.

### Complex continuation

The positive part of the support is relatively clopen and squaring followed by inversion is a homeomorphism there.
The stationary equation puts both \(1/2\) and \(1\) in the squared support, so \(K\) is perfect and nowhere dense with extremes \(1,2\).
The integral for \(F\) agrees with the geometric expansion near zero.
A local extension across \(K\) would be real on the interval by density of real gaps.
Uniform decay of its imaginary part on a shorter interval contradicts the positive kernel integral, which is at least \(\pi/2\) times the mass of an interior subinterval meeting the support in its interior for every sufficiently small height.

In the coordinate \(\phi=a+w^l\) the two radial exclusions \(a\pm |w|^l\in K\) are closed and nowhere dense for positive radii.
A common free circle connects the sectors, giving a dense local complement meeting just one global component.
The resulting component assignment is locally constant on the disk, so the germ equation holds meromorphically on the entire complement.
A nonempty inverse image has no isolated points by perfection and the local power map.
It cannot lie in the finite union of discrete exceptional sets from the derivative and a separable minimal equation.
At a remaining point the simple holomorphic branches are distinct, so the connected local complement selects a single branch.
Local inversion would give the forbidden extension of \(F\).

I accept the omitted-value estimate in [KRS11, arXiv v1, pp. 5–6](../../literature/pdf/KRS11--arxiv-v1.pdf#page=5), specialized after Corollary 2.7.
The function \(\phi-1\) omits \(0,1\) and starts at \(-1\), giving \(2/\lambda_{1,1,1}(-1)=\Gamma(1/4)^4/(2\pi^2)\), consistent with the [derivative step on p. 16](../../literature/pdf/KRS11--arxiv-v1.pdf#page=16).
The repeated \(1/k\) in the hypothesis of Lemma 4.11 there is immaterial for \(j=k=l=\infty\).
I did not audit the underlying metric estimates.
The stated integral bound gives \(\Gamma(1/4)\le18/5+e^{-1}<4\), and \(256/18<15\).
For \(2z/(1+z)\) the complementary fraction \((1-z)/(1+z)\) has positive real part, and \((1-F(w))/w\) is regular at zero on the simply connected image half-plane.
Thus the example works for both series.

### Finite places and product

I checked [C2301 v1 (1)–(6)](../../claims/Yin_C_A2301_v1.md#statement) at the [thirteen primes](../../claims/Yin_C_A2301_v1.md#the-parameter-one-eighth).
The moment recurrence is the same after reindexing.
For each prime I computed the first positive order of \(-8\) by successive powers modulo \(p\), counted factors of \(p\) in \(1-(-8)^r\) and checked both inequalities in C2301 (2).
I found no root of \(H\) by evaluating C2301 (4) over the whole prime field.
At zero I used the coefficient of \(t\) in \(C_d(t,1)\) for the divided polynomial.
In the [block argument](../../claims/Yin_C_A2301_v1.md#passing-between-successive-multiples-of-the-order), (11) restricts the intervening rows modulo \(p\) to their own block and (13) restricts row \(kr\) to \(1\le d\le r\).
Equation (12) and division by \(n\) retain the unit recurrence even for \(p\mid k\).
This gives integrality of \(B_n\) and equality in the valuation bound at every multiple of \(r\).

At \(R=p^{-\alpha}\) the scaled coefficients are bounded above by \(p^{s_p(n)/(p-1)}\), at most linear in \(n\ge1\).
For \(n=r(p^j-1)\), \(r<p\) makes the digit complement exact, giving \(p^j\).
Each fixed such term approaches its boundary size from below, forcing divergence of the norms while preserving convergence at every smaller radius.

The largest maximizing index adds under multiplication, as in the polynomial comparison of [C2244 (6)](../../claims/Yin_C_A2244_v1.md#orders-of-the-three-substitutions).
For \(0<|\phi_p|_s<R\) the summand norms tend to zero.
Among maximizing powers the largest exponent has a strictly larger last maximizing index than the others because \(\phi_p(0)=0\).
Its contribution survives, giving the substitution equality also for real radii outside the value group.
A coefficient exceeding \(R\) forces a crossing strictly inside the disk by continuity and strict increase.
After clearing denominators the leading coefficient norm stays positive uniformly from half that radius onwards, while all coefficient norms stay bounded up to the crossing.
Multiplicativity then precludes the divergent root norm.

I checked all thirteen exponents and strict integer power inequalities exactly.
The product of the integers \(l_p\) is \(14274172247873826024650833920>140\cdot100^{13}\).
The linear coefficient of either integral pullback gives \(c=9m/7\) for a nonzero integer \(m\), hence the product outside \(S\) is at most seven.
The integral series itself supplies an analytic germ on each finite disk, and convergence of \(\chi\) supplies the required map \(c\chi\) with derivative \(c\).
Together with \(c\phi\) and rational factorization this yields the strict bound \(7\cdot15/140=3/4\), with constant \(\phi\) immediate.

### Scope of the comparisons

[CDT25, author copy, Theorem 2.0.1, p. 9](../../literature/pdf/CDT25--author.pdf#page=9) separates a formal tangent-to-identity parameter from a complex map of derivative modulus greater than one.
The required holomorphic pullbacks near the closed disk suffice for the complex hypothesis here.
The formal condition alone imposes no explicit convergence requirement at \(S\).
If the auxiliary series and its composition with \(\chi\) are integral at a given prime and its linear coefficient is a unit there, comparing each degree solves for the next coefficient of \(\chi\) over \(\mathbb Z_p\).
[CDT25b, PDF pp. 5–6](../../literature/pdf/CDT25b.pdf#page=5) indeed uses separate local maps in the setup of Theorem 2.6.
These passages support the comparisons only.
The proofs of the arithmetic theorems lie outside this review and supply no premise here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2936 v1 statement](../../claims/Yin_C_A2936_v1.md#statement) | Both series, all allowed placewise substitutions, bounds (1) and (2), example and limitations. |
| [Finding](#finding) | [C2936 v1 argument](../../claims/Yin_C_A2936_v1.md#argument) | Whole proof, including the cited input interfaces, complex continuation, finite-place norms and exact arithmetic. |
