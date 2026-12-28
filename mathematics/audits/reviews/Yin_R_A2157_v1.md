---
author: Yin
---

# Resolvents and finite permutations along a rational spectral branch

## Finding

At 2026-12-28T12:12 UTC I independently checked the whole statement and argument of [C2192 v1, initial decision](../../claims/Yin_C_A2192_v1.md#decision-initial) for Yin.
I worked in a separate agent context with no role in developing the proof.
I received the fixed proposal and the scope of its dependencies, then inspected the three cited Claims at the interfaces below without consulting prior findings, development discussion or author defenses.
The argument establishes the stated conclusions.

### Transfer and count

The spectral inclusion allows uniform approximation of both sides of (1) with a continuous test on the preceding spectrum.
A finite group-ring inverse excludes its parameter from that spectrum, and all its powers still have finite support.
For the parameter at infinity the polynomial tests already suffice.
After clearing the multiplier, the resulting finite-support tests include \(g(X)F(X)^h\) for every \(h\) with the same nonzero polynomial \(g\).
For a finite pole \(c\) of the reduced \(P/Q=F\), Bézout puts \(1/Q\), hence \(1/(x-c)\), in \(\mathbb C[x,F]\).
The expansion therefore works with just one factor \(g\) for every power.
Taking \(h=1+\operatorname{ord}_c g\) leaves a simple pole with nonzero coefficient, as required for (2).
Infinity itself is already included.

For \(f_i=P/Q\) in reduced form the derivative numerator has order \(e-1\) at local degree \(e\), including at poles by reciprocation.
Reversing the polynomials gives order \(2d-2-\deg(P'Q-PQ')\) at infinity.
The critical point zero lies outside all the counted fibers since \(0\in S_{i-1}\).
Thus \(s\ge2\) parameters yield at least \(ds-(2d-3)\ge2s-1\) distinct parameters, with infinity added if absent.
A finite pole supplies the first parameter besides infinity.
On the initial polynomial run, right multiplication of \(A_i\) by the rational-coefficient denominator evaluated at \(X_i\) gives exactly the polynomial multiplier required in C2191 by bimodularity.
Hence the first nonpolynomial step occurs by \(l+1\) if \(n>l\), giving both exponents claimed.

### Representations

Restriction to \(J\) preserves the two inverse equations.
The evaluated determinant at an allowed finite parameter is therefore a unit away from \(B\).
Primitivity excludes a common zero of the coefficients of \(N\) in \(z\), so the clearing denominator has no finite zero outside \(B\).
Variation forces positive \(u\)-degree since \(P\) is monic in \(z\).
Unless its leading numerator coefficient vanishes at the parameter, the specialization has a finite root in \(B\).
Each such root gives a nonzero polynomial condition of degree at most \(ks\), proving (3), including the indicated two possible poles for twists.

A permutation evaluation preserves selfadjointness, so \(\alpha\) is real even outside the regular spectrum.
By (4) every successive argument stays nonzero and within the same interval.
The ordered composition in (6) follows by continuous tests, and membership in the algebra of \(J\) forces the finite coefficient support into \(J\).
Clearing denominators on the right permits evaluation on the eigenvector since the denominators are nonzero at \(\alpha\).
The fixed product \(L\) of the matrix denominators makes every \(LB_h\) integral, and coefficient deletion and multiplication give the asserted \(C R^h\) bound with \(C\) independent of \(h\).
All embeddings of \(\mathbb Q(\alpha)\) send \(\lambda_h\) to eigenvalues of the permutation evaluation of \(LB_h\), even if \(\lambda_h\) generates a smaller field.
Taking roots of the nonzero integer norm bound removes all fixed costs.
Together \(q\le b\) and \(b|f_i(x)|\le(b|x|)^2\) give (5), also for an empty composition.

### Signed strings

The Gram bounds and sign symmetry give the comparison in C2190, and every forward infinite tail supplies the required spectral accumulation.
For \(m>2\) simplicity and positivity allow just one root of weight one half.
The rational moment systems and linear greatest common divisor in C2191 apply before any polynomial specialization.
The interpolation coefficients are consequently over \(\mathbb Q(x)\) and regular on the spectrum.
Clearing them on the right preserves the intertwining identity and gives multiplier \(Q/2\).
Bounded word patterns and subgroup membership tests give finitely many systems, and cross multiplication on an infinite spectrum forces uniqueness of the rational function for each system.
The resulting finite lists and order two at zero yield uniform constants in (4).

Centering the marked extraction preserves all fixed word tests on both sides, including signs, subgroup memberships and torsion-freeness.
Testing on finite vectors passes \(P(X)^2\le M^2 V(X)^2\), so a spectral zero of \(V\) would also annul \(P\).
Thus the cleared transfer identities recover (1).
Congruence clears the weighted inequality even before knowing commutation in the limit.
After inversion the resulting polynomial norm bound excludes any image point outside the preceding spectrum by uniform approximation.
This avoids assuming strict Hankel positivity in the limit.
The uniform count now applies arbitrarily far back from each fixed endpoint, and (3) rules out characteristic polynomial variation there.

I checked the local ramification calculation directly.
The Stacks citation serves attribution only and received no separate source audit here.
This finding covers the dependency uses below and makes no independent assessment of their full proofs or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2192_v1.md#statement) | All hypotheses and conclusions, including uniformity and the two-sided limit. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2192_v1.md#argument) | Whole proof of (2), both counts, (3), (5), transfer extraction and passage to the limit. |
| [Finding](#finding) | [C2191](../../claims/Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Polynomial prefix bound, rational moment systems and linear common factor. |
| [Finding](#finding) | [C2190](../../claims/Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Simple roots, order at zero, weight, interpolation, repeated comparison and subgroup extraction. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Fixed Gram bounds, signs, infinite tails and centered marked extraction. |
