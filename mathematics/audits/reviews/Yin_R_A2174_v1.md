---
author: Yin
---

# Divergent unitary traces and congruences on the integral functions

## Finding

At 2026-12-28T15:05 UTC I independently reviewed for Yin the entire statement and argument of the [initial proposal](../../claims/Yin_C_A2209_v1.md#decision-initial) of C2209 v1.
I was a separate agent outside proof development and received the fixed proposal and the scope of the check.
I used the necessary input texts without development discussions, author defenses or prior review findings.
The argument establishes the stated conclusions for the sum trace and for every normalization in (4).

At \(p=2,N=1\), C2179 supplies the required finitely generated group, torsion restriction and injective Gram matrix.
The sparse reduction of C2206 preserves injectivity and divergence by bounded invertible operations.
Padding by identities permits the isolated eight slots because the last row and column each have exactly six vacancies after the two positive terms.
The remaining deficits still match.

Each doubling contributes \(F_i/4\) to the off-diagonal square, while the last difference of involutions contributes \(F_r\).
Thus multiplication by \(L\) gives the factor \(16\) in (5), and the squared denominator bound is \(4L\).
The mass \(6k\) at \(16\) before multiplication by the phases supplies positive density throughout the interior of \([0,4L]\) since the other factors can approach their maxima.
Injectivity excludes an atom at zero and the phase logarithms are integrable, leaving the divergent negative logarithm from \(A\).
Symmetry under conjugation by the last involution splits the real-part law equally between the two semicircles.
This proves Haar equivalence and permits the generic minor test with trace multiplier \(c\).
In C2207 (9) the extra phases scale \(s>0\) by a factor in \((0,1]\) almost surely.
The kernels remain strictly ordered and bounded by one, and their dyadic sum dominates a positive constant times \(1+\lfloor\log_2(1/s)\rfloor\).
Bounded convergence for the limit and nonnegative integration for the sum give (1).

The scalar summand reduces the whole recursion and has trivial group dependence, so finite group support gives finite Fourier support there.
On the common orthogonal complement of the two slot columns, \(X^2=1\).
The upper diagonal of \(U\) then yields (6), where taking even and odd parts recovers both polynomials almost everywhere since \(t_0\sin\theta\ne0\) almost surely.
The product with \(\beta\) is bounded in the pointwise spectral formula, and the endpoints are null.
The overlapping intervals with \(t_0\) tending to one determine a single pair of polynomials.

On the unnormalized sign column instead, \(X^2=1/16\) and a single output coordinate reads the scalar up to sign.
In the recurrence the highest degree rises by one with factor \(y\), whereas the opposite extreme reaches only degree \(-(j-1)\) for \(P_j\).
The two diagonal evaluations therefore separate \(a_m\) and \(a_{-m}\), with extreme coefficients in all variables equal to \(\pm a_{\pm m}/L^m\).
Subtracting in these evaluations preserves integrality by the recurrence.
For the reverse inclusion the factors \(pq,qp\) have denominator dividing \(32\) by the overlap.
Since \(16^j T^jv=v(A^*A)^j\) and \(16^j T^jw=w(AA^*)^j\), the denominator of \(T^j(p+q-pq-qp)\) divides \(32\cdot16^j\).
Summing up to \(j=m-1\) bounds the denominator of \(T^m\) by \(2\cdot16^m\).
The quadratic relation then gives the common multiplier eight, also for mixed products.

The two copies of \(A^*A\) in the law of \(16X^2\) give the factor \(c/(8k)\) in (7).
At two, each term of the product difference before scaling has valuation at least \(r+v_2(j)\), even with the loss of one power for the group trace.
Condition (4) leaves at least \(1+v_2(j)\) after scaling, and the denominator is a unit at every odd prime.
This includes \(c=n\) for the sum trace and \(c=1\) at \(r=u+4\).
Setting \(m_0=c\) adds exactly \(cQ_j(0)/2=cL^j\) to the companion trace calculation.
The primitive cycle argument applies to constants as well as positive exponents.
Mixed monomials reduce to scalar multiples of single powers, and a primitive length dividing \(qj\) but not \(j\) already supplies the full prime power.
This proves (3) for arbitrary square matrices over \(\mathcal B\) and hence over \(\mathcal D\).

The divisor argument in C2208 proves the assertion for both exponential signs directly.
The BGW21 source note identifies the corresponding congruence and exponential formulas for attribution.
I checked that use of the note without independently inspecting the external edition.
This review accepts the fixed dependencies at the interfaces below and covers neither their full upstream proofs nor completion of the torsion-free Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2209_v1.md#statement) | Both normalizations, spectral and rank claims, integral and complex intersections, all matrix trace congruences and both exponentials. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2209_v1.md#argument) | Whole construction, phase estimates, measurable functions, both divisibility directions, moment transfer and closure under matrices. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | First marking at two, torsion and injective divergent input. |
| [Finding](#finding) | [C2206](../../claims/Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Sparse reduction, slot partitions, projection overlap and phase logarithm. |
| [Finding](#finding) | [C2207](../../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Four-phase recursion, singular law, logarithm and kernel bounds used with additional phases. |
| [Finding](#finding) | [C2208](../../claims/Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Prime power counts with and without torsion, primitive cycles and divisor inversion. |
| [Finding](#finding) | [BGW21](../literature/BGW21/readme.md#the-dold-congruence-and-the-exponential) | Recorded attribution for the formal series implication. |
