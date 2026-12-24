---
author: Yin
---

# Short relations and logarithmic determinants for commuting conjugates

## Finding

On 2026-12-24T23:08 UTC I independently checked the full statement and argument of [C1795 at its initial decision](../../claims/Yin_C_A1795_v1.md#decision-initial), including both examples in the sharpness comparison.
I worked in an isolated agent context outside proof development, with the fixed proposal, mathematical prerequisites at their invoked scopes and applicable rules.
I received no proposer discussion, defense or earlier review of this submission.

**The argument passes with the stated C1794 inputs as premises.**
The identification bound, the uniform rate and its sharpness follow without a further hypothesis.
Acceptance still requires confirmation of the separately inspected C1794 inputs.

**Recovering the subgroup.**
The first period relation makes both orbit modules quotients of the same integral cyclic module, even when the second quotient group was initially unrestricted.
The kernel is saturated by torsion-freeness.
Over the complex numbers the shift has simple spectrum in the domain, and the rational kernel selects whole orders by the [automorphism argument in C1492](../../claims/Yin_C_A1492_v1.md#passing-to-a-cyclic-character), which works for even orders too.
The geometric sum in (3) selects roots of order dividing \(m\).
Every proper divisor of \(m\) divides \(m/p\) for some prime \(p\mid m\), so the product leaves exactly order \(m\), including order one by the empty product.
Reduction modulo \(T^d-1\) cannot increase the sum of absolute coefficients.
The bound \(2^{\omega(m)}\le m\) and at most \(2(d-1)\) shift letters put all tests within the asserted budget.

**Recovering the extension.**
For \(v=u^d\), the nonzero invariant component from C1794 fixes the coefficient sum \(k\).
Every present prime power contributes its monic cyclotomic factor, of value \(p\) at one, to any representative of \(v\).
The factors have disjoint roots, giving \(J\mid k\) with all multiplicities.
The coprime denominators in \(k/d\) allow the prescribed residues even for negative \(k\).
Each indicator has period dividing \(p^a\), excluding mixed orders.
Varying a present digit \(j\) with the others held fixed multiplies a primitive character of order \(p^j\) successively by a primitive \(p\)-th root, so its sum vanishes.
The resulting vector therefore represents \(v\) and satisfies \(d|b_0|\le K+d\omega(d)\).
Including the shift letters gives cost at most \(K+2d\omega(d)+3d\), also for \(d=1\).
The common relations reduce every word trivial in the first group to the same trivial normal form in the second.
The resulting surjection is injective on the subgroup already identified, so its kernel embeds in the finite cyclic quotient and is trivial by torsion-freeness.

**Comparing determinants.**
On both independent shifts, zero shift degree retains the original relation test and nonzero degree excludes the identity.
For nonzero weights division by \(2^s\max(|a|,|b|)\) meets the boundedness hypothesis of C1789 and subtracts the same constant from both log averages.
Each binomial has integrable logarithm by the Haar law, including a root on the unit circle.
The maximum changes by at most the sum of the two absolute errors, so C1792 (3) and (6) sum over factors without an independence assumption.
The bounded increments retain their degree at each scale, and the arbitrary constant difference stays in the exact phase in the polynomial approximation.
The total degree \(O_s(M^2)\) thus costs \(2n+O_s(M^2)\) letters, permitting \(n\asymp R\) and dyadic \(M\asymp_s\sqrt R\).
With a single nonzero weight, unitary translation preserves the singular values and the Haar law gives identical logarithms.
For bounded radii the tail in C1794 (1) is integrable and the normalized norm is at most \(2^{s+1}\).

For nonisomorphic markings, (2) forces \(R\ll N\log(2N)\) at each finite quotient.
When \(K<2sd\) one has \(N\le 2sd\), and otherwise \(N=K\).
The respective bounds in C1794 (2) therefore cost \(O_s(\log(2N)/N)\), which after multiplication by \(\sqrt R\) is bounded by \(O_s((\log^3(2N)/N)^{1/2})\).
The common trinomial reorientation preserves the subgroup and costs at most two letters per generator.
If both shifted coefficients vanish the determinant is constant across the markings.

**Sharpness and sources.**
The line and circle in [C1792](../../claims/Yin_C_A1792_v1.md#reading-short-words) both have infinite shift and torsion-free abelian lamps.
Relative to the translated marked lamp, the interval \([-R,R]\) injects modulo \(2R+1\), and the coefficients on the three distinct labels are \(1,-1,1\).
The single lamp logarithm has mean zero and finite positive variance \(v\), so the [period asymptotic in C1216 (1)](../../claims/Yin_C_A1216_v1.md#moving-lamps) gives the difference asymptotic to \(\sqrt{v/(2\pi(2R+1))}\).
I found no missing source input in the proposed argument.
This review checks the cited interfaces and does not certify the underlying proofs anew or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1795_v1.md#statement) | Both bounds, common coefficients, all radii in scope and sharpness for integral trinomials. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1795_v1.md#argument) | Full proof from the order tests through the extension relation, shift comparisons and lamp examples. |
| [Finding](#finding) | [C1794](../../claims/Yin_C_A1794_v1.md#decision-initial) | Invariant projection, normalized tail, finite quotient costs and reorientation at the stated premise scope. |
| [Finding](#finding) | [C1792](../../claims/Yin_C_A1792_v1.md#decision-reviewed-local-levels) | Binomial estimates (3) and (6), polynomial degree, ordered word cost and lamp comparison. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary determinant formula with normalization and the independent shift trace, including periodic actions. |
| [Finding](#finding) | [C1492](../../claims/Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Cyclotomic automorphisms for the rational kernel at arbitrary orders. |
