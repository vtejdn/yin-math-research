---
author: Yin
---

# Uniform length bound for polynomial spectral branches

## Finding

At 2026-12-28T12:02 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2191 v1](../../claims/Yin_C_A2191_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal and its cited inputs without prior findings or proposer discussion.
The proof passes, including the alternative hypothesis on finite conditional laws and the application with subgroup expectations in the [repeated Gram test](../../claims/Yin_C_A2190_v1.md#a-test-on-a-repeated-gram-string).

**Integral leading coefficients.**
Infinite spectrum gives independence of the powers at every finite degree, so one rational minor bounds the denominators at that degree.
The candidate \((qx)^h\) and closure of integral outputs under products give existence and submultiplicativity of the minima.
The summed trace gives the Euclidean inner product of integer coefficient vectors.
The positive Gram determinant is therefore at least one.
Passing to the probability law contributes \(k^l\) and the permutation expansion of the squared Vandermonde gives the factor \(1/l!\).
Under the power \(1/(l(l-1))\) these factors disappear for each fixed matrix size, and the weights \(2j/(l(l-1))\) on the roots \(a_j^{1/j}\) sum to one and escape every finite prefix.
This proves (4) even if the limit was initially allowed to vanish.
In (2) clearing the matrices' denominators works for every minimizing input at once because subgroup restriction preserves integrality.
The nonzero leading term has degree \(dh+\deg g\), so taking \(h\)-th roots gives precisely the factor \(|A|\) in (5).

**Uniform strictness.**
The degrees \(r+ds\) run once through \(0,\ldots,dl-1\).
In (6) the leading factor has exponent \(dl(l-1)/2\), and the block expansion contributes at most \(d^{dl}R^{ld(d-1)/2}V_l(J)^d\).
The stated power gives \(|A|c(K)^d\le c(J)\).
Applying this first to powers of a monic polynomial yields the sharp monic bound without using (7).
For the leftmost maximizing point this bounds the product of its distances to the others from below.
Each added negative point gains a factor \(1+r/(2M)\) on each of those distances, and its remaining distance is at least \(r/2\).
The factorial bound on the equally spaced points gives the claimed internal product after taking the square root of the product over all ordered pairs.
Thus the positive linear term in \(\epsilon\) dominates the quadratic loss uniformly, using \(0<c(S)\le M\).
Successive subtraction of the leading terms uses only \(M,q,D\) by (4).
Vanishing to order at least two at zero then gives a common invariant interval.
The opposite factors \(|A|\) and \(1/|A|\) cancel on multiplying (5) and (6), and iteration raises the last base to the product of the degrees.
This gives (3) and hence bounded length since the product is at least \(2^n\).
Decreasing the gain covers the empty product.

**Conditional laws and the signed application.**
Rational row reduction preserves the existence of a witness with nonzero denominator, and cross multiplication on an infinite spectrum gives the same function even if the new denominator has zeros before cancellation.
The largest order with a nonzero Hankel determinant gives the support size off a finite set by positivity and the finite support bound.
At those points the monic annihilator is determined by the invertible moment matrix, including for a single atom.
Clearing the quotient by \(z-f(x)\) isolates the designated atom with nonzero weighted value generically.
The resulting identities extend to every spectral point after clearing denominators because the original moments are regular there.
The order \(Y^j b_j(X)l(X)\) puts the subgroup coefficients \(b_j(X)l(X)\) on the right, exactly as required for (2).

For \(m>2\), simplicity and positivity exclude two roots of weight one half at every ordinary specialization.
The selected root exists by C2190, so the common divisor over \(\mathbb Q(x)\) is linear, and a polynomial root consequently has rational coefficients.
C2190 supplies its order two at zero, its spectral image and the accumulation required for every level of an infinite string.
With \(q_0,K\) the denominator and coefficient bound of C2074, \(q_0^2 X_j\) is integral and \(\|X_j\|\le 1+(K/q_0)^2\).
The argument needs neither a uniform positive lower bound on the masses nor a uniform upper bound on the moment degrees or the number of atoms.

**Limits.**
The audit checks the stated uses of the fixed inputs and does not re-audit their full proofs or assess completion of the torsion-free task.
C2187 motivates the integer minor argument, which C2191 supplies directly.
The transfinite diameter estimate for polynomial images and the monic Chebyshev bound are proved locally.
Bibliographic attribution for these classical estimates was outside the supplied inputs and remains unchecked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2191 statement](../../claims/Yin_C_A2191_v1.md#statement) | Uniform bound, finite conditional laws and signed Gram runs with polynomial branches. |
| [Finding](#finding) | [C2191 argument](../../claims/Yin_C_A2191_v1.md#argument) | Whole proof of (3), including (4)–(7), branch extraction and the application. |
| [Finding](#finding) | [C2190](../../claims/Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Hankel reconstruction, residue formula, distinguished root and spectral conditions in the repeated test. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Infinite string, square denominator, common norm bound and sign and Gram hypotheses. |
| [Finding](#finding) | [C2187](../../claims/Yin_C_A2187_v1.md#decision-reviewed-spectral-rectangles) | Motivating use of integer minors in the polynomial observations. |
