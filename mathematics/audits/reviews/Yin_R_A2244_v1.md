---
author: Yin
---

# Independent review of uniform powers on each unit of singular mass

## Finding

At 2026-12-29T06:58 I independently reviewed the whole statement and argument of [C2276 v1 as proposed](../../claims/Yin_C_A2276_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and checked the inputs below at their points of use, without prior project review findings, development discussion or author defenses.
**Both (1) and (2) pass this review** for the fixed construction and expression forms, uniformly over the allowed markings and scalar values on the defined domains.

### Scalars and matrices

C1754 gives positive finite determinant for every nonzero scalar and finite logarithmic integrals off zero for the matrices.
Its conversion to finitely many scalar formulas still applies with extra complex parameters.
Only pointwise finiteness is needed from its coefficient-dependent tail estimates.

In (3) the restriction of the low space of \(V\) for the product loses at most the trace of the high projection of \(U\), by applying that projection to \(V\) on the low space.
The product acts there on its natural domain, as does the sum on the intersection of the low spaces.
This proves the two bounds even for affiliated entries.
They give a uniform upper tail after dividing each summand in (2) by the common maximum when positive.
Integrating the positive logarithm suffices for (2), and a zero maximum forces every summand to vanish.

For a nonzero entry \(y\) eliminated using pivot \(p\), the ratio \(\Delta(y)/\Delta(p)\) is at most one.
Both \(y/\Delta(y)\) and \(\Delta(p)p^{-1}\) have uniform upper tails on the finitely many pivot branches, so (3) controls either order of multiplication.
The invertible shears preserve rank and cost two factors of \(v\) in the two-sided comparison with the diagonal, with the third factor coming from the pivot tails.
In (4) the upper cutoff leaves at most \(j-1\) scales strictly above \(b_j\), and the lower cutoff counts at least \(j\) scales strictly above \(b_j/2\).
This handles ties and gives exponentially decreasing tails for the absolute logarithm relative to \(b_j\) on the unit interval.
The mean shifts by a bounded amount, and every sufficiently small positive power is integrable uniformly in both directions.
Rank zero has no intervals.

### Central products

Clipping the old coefficients changes every singular count by at most the sum of the removed support traces, uniformly in the character.
This justifies passage from bounded product traces to the averaged laws and measurable truncated logarithms.
On the separating circle of C1746 the largest coefficient in a unit direction has modulus at least \(k^{-1/2}\).
C542 therefore gives the stated small-value estimate independently of the exponents, with the one-character case immediate even on a trivial torus.
The strip of width \(c_k p^k\) about each preceding span has probability strictly below \(p\) for small enough \(c_k\).
The selected rows have bounded cofactors and determinant modulus at least \(c_k^k p^{k^2}\).
Interpolation uses (2) only at the old node, with the phases allowed as parameters, and yields \(p^{k^2}\le Ct\).
This works whenever some coefficient is nonzero, proving injectivity as well as ruling out a positive measure of zero fibers.
The split at \(b\sqrt t\) gives the lower tail, and the old scalar sum estimate controls the upper tail.

Polynomial growth forces \(|SF|<2|F|\) at bounded depth.
The resulting homogeneous system is right linear over the old division ring, and the leading term argument excludes solutions with just one nonzero polynomial.
The identity \(AU=BV\) gives \(A^{-1}B=UV^{-1}\) in the required order.
The finite support patterns and bounded elimination sizes give finite lists of coefficient formulas at each operation.
Applying (3) to the fraction and its inverse then uses reciprocal scales.

### Free products

Gluing the input and output variables preserves the excess of one variable over the equation count.
Reversal is used only for invertible scalars.
Uniqueness for both prescribed endpoints gives full square rank and hence full row rank for every nonempty block.
In the FK52 calculation all factors are bounded at each fixed \(g\).
Multiplying the normalized log determinant by the matrix size gives the summed trace convention.
Since \(\det g=1\) and each stack of coisometries has norm at most \(\sqrt{m+1}\), \(F(g)\) is bounded below by the average of the two summed log determinants of \(S_j\) minus \(\tfrac N2\log(m+1)\).
The positive sandwich formula for the increment needs no bounded inverse of \(D_R\).
The coisometry identity gives a uniform quadratic remainder at the identity, so failure of (6) would give a fixed decrease along the negative normalized traceless direction.

For either selector the trace loss on any scalar projection is at most \(1/4+1/2\).
The contractions \(Q_iP\) are old matrix expressions even when \(g\) depends on the entire evaluation.
The discarded intervals contribute strictly less than \(1/4\) in total squared mass for one uniform choice of \(\delta\).
Thus the integer sum of retained counts is at least \(\mathrm{Tr}(P)\), and their inverse moments bound the deficit uniformly by \(C'q^\alpha\).
There is at least one equation block since the selectors are distinct, and the scalar row supplies another measurement.
The amplified Gram matrices are free over the matrix base, including \(u_j^*u_j\) whose centered part vanishes.
C1613 (2) applies with \(d=N\) and its linear error is absorbed since \(\alpha\le1\).
Reciprocation in (8) gives upper tail exponent \(\alpha/(2N+2)\) for both pseudoinverses.
The last coordinate column lies in the image by solvability for the chosen endpoint.
Applying the opposite row to its unique preimage gives \(x/b\) and \(b x^{-1}\) for the same \(b\), completing the induction.

### Sources and limits

The declared locators supply the inputs used, including the sparse polynomial estimate recorded in C542 and the finite tracial form of bounded multiplicativity in FK52.
I found no missing substantive source input in this argument.
This review accepts the stated inputs at those interfaces and does not independently certify their full proofs, reopen the original literature or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2276_v1.md#statement) | Both powers on every unit of positive mass and the scalar sum bound throughout the stated family. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2276_v1.md#argument) | Whole proof, including both inductive operations and uniformity through rank changes. |
| [Finding](#finding) | [C1754](../../claims/Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Construction, integral ranks, division ring, finite scalar conversion and logarithm finiteness. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#decision-reviewed-mask-entropy) | Estimate (4) for a one-variable Laurent polynomial of bounded support size. |
| [Finding](#finding) | [C1746](../../claims/Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Separation of distinct characters by translation along a circle in (3). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products for the square stacks and positive sandwiches. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Estimate (2) for the two bounded stacks over the scalar matrix base. |
