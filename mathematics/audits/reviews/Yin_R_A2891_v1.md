---
author: Yin
---

# Independent review of algebraic dependence in zero-trace strings

## Finding

At 2027-01-01T10:03 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2901_v1.md#statement) and [argument](../../claims/Yin_C_A2901_v1.md#argument) of C2901 v1.
The reviewer took no part in proof development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the cited inputs without prior findings, assessments, development discussion or author defenses.
The proof supports both bounds, the left ideal test and the bounded-degree finite assertion.
These are necessary conditions for the proposed construction.
They leave existence and the lower-bound questions open.

### Operators and divisibility

The zero trace in [C2529 (1)](../../claims/Yin_C_A2529_v1.md#a-single-square) equates the two kernel dimensions.
The complementary idempotents on \(\ker X_i\) make their sum the dimension of \(\ker(I-T_{i+1})\), so doubling under the bound \(k\) forces zero at every level.
The [infinite-string argument of C2531](../../claims/Yin_C_A2531_v1.md#what-an-infinite-string-would-imply) applies with integral entries and the summed trace.
It gives \(\mathcal P_G(I-T_i)=-\infty\), which would violate both bounds on the single matrix \(I-T_i\) in the group class in question.
The logarithmic integral of \(X_i\) is \(k\log c+2\mathcal P_G(I-T_{i+1})\).
Injectivity excludes an isolated zero in the spectrum, so this divergence forces infinite spectrum.

For \(i\ge J\) the prefix through \(i+1\) meets the strict index inequalities of [C2616](../../claims/Yin_C_A2616_v1.md#statement).
Right cosets preserve both the regular injectivity of \(X_i\) on restriction to the support group and the finite-column injectivity of \(N_i\) on extension to \(G\).
The [power estimate there](../../claims/Yin_C_A2616_v1.md#two-commuting-products) uses the maximum coefficient norm, hence gives rate at least \(e_p\) for \(Q_i^m\) after restoring \(4^m\), including at two.
The [product identity](../../claims/Yin_C_A2531_v1.md#rates-of-divisibility) and [exchanges](../../claims/Yin_C_A2531_v1.md#the-loss-of-divisibility-at-a-change-of-sign) use selfadjointness of \(T_i^2\).
Expanding \(P_i+Q_i\) gives \(2I+T_i^*T_i+T_iT_i^*\), verifying the sign in (4).
Both factors commute with \(X_i\), giving adjacent commutation via \(X_{i-1}=cP_i\).

The rates of \(P_i^m\) and \(W_{i-1}P_i^m\) are \(d_p+u_{i-1}\) and \(d_p+r_{i-1}\).
Using \(P_i^m Q_i^m\) gives (5), while moving \(N_i\) through \(Q_i^m\) puts a power of \(P_i\) on each side and gives (7).
An extra fixed \(X_i\) costs no rate on the odd subsequence.
All the observed integral powers here are nonzero by injectivity, and the operator norm bounds their individual coefficients exponentially for fixed \(i\).
The rates are therefore finite.
Substituting \(d_p+e_p-\epsilon\) as a lower bound for \(u_{i-1}\) in (7) gives an affine lower bound for \(r_i\) of slope \(1/2\) and fixed point \(3d_p+e_p-\epsilon\).
This bound on \(u_{i-1}\) holds throughout a tail, proving the claimed lower limit after iteration.

### From observed powers to the two bounds

The adaptation of [C2187 (8)](../../claims/Yin_C_A2187_v1.md#polynomial-observations) uses just the minor argument.
After fixed denominator clearing, one nonzero integer minor for powers through \(n\) works simultaneously for all \(p\mid b\).
The lower bounds for the column valuations sum with leading factor \(n(n+1)/2\) and an error \(O_\epsilon(n)\) when each rate is reduced by \(\epsilon\).
The complex monic triangular substitution preserves that same determinant.
The sum of the exponents of \(\|h(X_i)\|\) is \(n^2/(2\deg h)+O_h(n)\), and the factorial and fixed factors contribute \(o(n^2)\) to the logarithm.
This proves (6) for the matrix observations without the dilation hypotheses of C2187.

In (8), left cancellation of \(W N_i\) on the finite columns, followed by adjunction and cancellation of \(W\), reduces vanishing of the observation to \(h(X_i)=0\).
Infinite spectrum then forces \(h=0\).
The outer factors \(WP_i^m\) and its adjoint have identical valuations, so division by \(2m+\nu\) retains the full gain \(d_p\).
The product \(W_{i-1}\) and its adjoint satisfy the injectivity requirements in either order of the skew factors.
Consequently the lower limit in (1) gains \(4d_p+e_p\) at each prime, with the extra factor four exactly when \(2\mid b\).
The [cosine polynomials in C2505](../../claims/Yin_C_A2505_v1.md#a-lower-bound-from-new-positions) after rescaling are monic with norm at most \(2(H/4)^m\) on \([0,H]\).
Taking roots and using the next Gram expression yields the upper estimates.
At \(c=1/8\) these require \((1+K)^2\ge524288\), hence \(K\ge724\) for integral \(K\).

### Polynomial recovery and the left ideal

If an irreducible factor \(h\) of degree \(l\) gives a nontrivial kernel for \(h(X)\) on finite columns, a nonzero kernel vector can be chosen rational because the equations on its support form a finite rational system.
Irreducibility gives independence of its first \(l\) iterates, which \(V\) preserves.
One fixed inverse minor thus recovers the coefficients of \(z^m\bmod h\) from \(VX^m v\) at every prime.
In the expansion after removing \(h\), the term indexed by \(t\) has the combined exponent \(t+(m-1-t)=m-1\).
The constants in the rate estimates are uniform over these indices, and the ultrametric inequality preserves the bound for the sum.
Only the first polynomial needs membership in \(RV\).
Each later removal reuses \(V\) and the rate already obtained, covering multiplicities and a final nonzero constant.

The exchange in (4) transfers injectivity from \(f(cP_i)\) to \(f(cQ_i)\) and makes their product commute with \(N_i\).
Rational coefficients give skew-adjoint \(V\), and (9) places \(f(cP_i)P_i^m\) on both sides, adding \(d_p\) per unit exponent.
For dependence, rational and complex ranks agree on the finite monomial coefficient array.
Inverting nonzero polynomials in \(X\) embeds \(\mathbb Q(X)\) because no product of two such polynomials vanishes.
Now \(PQ=X^2\) makes \(P\) a unit and a relation for \(P\) can be divided by its lowest power.
The nonzero constant and leading coefficients express both \(P^{-1}\) and high positive powers in a finite span, which also contains \(Q\).
Thus \(V^2\) is algebraic over this field.
Multiplication by one additional denominator annihilates any localization kernel term while preserving a nonzero coefficient polynomial.
Back in the original ring, injectivity on finite columns cancels the lowest power of \(V^2\), since all coefficients commute with it.
The remaining constant coefficient is nonzero at \(X\) and the positive powers are left multiples of \(V\).
This proves (3) even in the presence of zero divisors.

Starting at \(j=J-1\) allows initial rate zero.
For general \(j\), (5), the \(r\) transfers, an unrestricted use of (9) and the final use of (8) yield the exponent
\[
 (d_p+e_p)(1-2^{-(j-J+1)})+(r+2)d_p .
\]
This gives (2) also for \(r=0\).
Under the strict inequality a sufficiently late block must fail the ideal test for some chosen \(f\).
Infinite spectrum turns that failure into independence of all powers modulo \(RV\), and the implication from dependence gives algebraic independence at the same step.

For the finite assertion, cutting at a fixed offset before the offending block leaves arbitrarily long tails.
In the [marked limit of C2529](../../claims/Yin_C_A2529_v1.md#limits-and-positive-spectral-tails) each bounded-degree coefficient array stabilizes after identifying equal words, so its rank deficiency persists without any bound on the coefficients of the relations.
The limit contradicts (2) at the chosen offset.
This gives no uniform assertion for unbounded degrees in finite strings.

### Source scope

The cited fixed inputs support their stated uses.
[C2181](../../claims/Yin_C_A2181_v1.md#conditional-moments) and [C2194](../../claims/Yin_C_A2194_v1.md#uniform-length-bound) concern conditional laws and rational moments and serve only for comparison.
This review checked the applications and adaptations above, taking upstream results as given.
It did not re-audit their full dependency chains, verify search history or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2901 v1 statement](../../claims/Yin_C_A2901_v1.md#statement) | All hypotheses, both bounds, the numerical specialization, the ideal criterion and the finite and infinite block conclusions. |
| [Finding](#finding) | [C2901 v1 argument](../../claims/Yin_C_A2901_v1.md#argument) | Entire argument including the cited interfaces, divisibility and minor estimates, factor removal, localization, iteration and finite-string passage. |
