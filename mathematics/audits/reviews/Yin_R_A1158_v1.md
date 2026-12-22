---
author: Yin
---
# Eigenvalue growth for cyclic rational matrix products with overlapping inputs

## Finding

On 2026-12-22T03:01 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [C1207](../../claims/Yin_C_A1207_v1.md#statement) at Git blob `c709407dd4212f781b1d090250e67ebbfbe68cdb`.
The reviewer had no part in developing the proof and formed initial findings from the fixed mathematics and its inputs before reading the assessment, without prior reviews or development discussion.
The argument establishes all three limits and the exponential deviation bound as stated.
This finding concerns the claim alone.

### Concentration and growth on the line

In [C542](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant), projection onto a coefficient of maximum norm preserves its height and can only decrease the number of terms.
The scalar lower tail, the deterministic upper bound and integration of the tails give (4) and (5) there, including the constant \(48K^3\) for the centered exponential moment.
In C1207 the integer substitution separates the finitely many monomials without changing coefficient norms, so the logarithm is integrable before conditioning.
The bound on exponents in each coordinate survives clearing denominators because one letter occurs in at most \(r+1\) steps even on the circle.
Conditional Jensen and Cauchy–Schwarz therefore give (5) of C1207 without any independence assumption on the matrices.

Stationarity gives subadditivity of the expected log norms, and integrability of the positive log norms of each step and its inverse controls both the lower rate and replacement of the final \(r\) steps.
For (6), summing (5) at \(t=n^{-1/2}\) over the diagonal intervals and single factors gives \(\mathbb E Z_n=O(\sqrt n\log(n+1))\) for the maximum absolute deviation of their log norms from their respective means.
The polynomial number of paths and bounded number of switches thus cost \(o(n)\) in expected log norm, also for negative rates.

### Product spans and the quotient

The coefficient description gives the same span on every full measure set of interior words.
Once the dimensions stabilize, multiplication by one invertible element on either side exhausts the concatenated span.
This justifies both dimension comparisons in (8) and the use of Fubini to choose a common algebra at the middle state.
The fixed path from \(b\) identifies the algebras by rational changes of basis.
Concatenation with that path removes dependence on the initial state, and multiplication by a fixed invertible element of \(H_n(z)\) removes the remaining dependence.
For a single step the two endpoint states may overlap, but the additional initial state is independent of each one.
Both longer spans are therefore generic, which justifies (11) without imposing a product law on consecutive states.

On the maximal growth quotient, conjugation by \(J\) permutes the simple module types transitively.
The displayed intertwining identity for \(D_0\) makes the map on the Hom space invertible, and a nonzero eigenvector embeds a representative invariant under \(J^l\).
Distinct types give a direct sum, which exhausts the quotient by simplicity for \(\mathcal C\).
After grouping \(l\) steps, shifting by one changes the expected log norms on consecutive summands by a bounded amount.
If there were two summands, orthogonalizing them in a fixed equivalent norm and wedging their maximizing vectors would contradict (12) via the diagonal compression on the second exterior power.
Hence the image of \(\mathcal B\) on \(E\) is irreducible and unital, as required for (13).

### Closing and taking limits

For \(n\ge m+r\) the first \(n-m\) steps use only the first \(n-m+r\) letter positions, leaving \(m-r\) independent positions for the closing product.
The two endpoint windows are disjoint.
By (13) and trace duality the coefficient map is injective for generic endpoints, so one nonzero maximal minor supplies a lower bound uniform in \(P\).
The logarithmic loss from this minor is integrable by (3), which permits averaging (14) even though \(P\) depends on the endpoints.
The trace is consequently a nonzero rational functional to which (5) applies.
Both bounds in (15) have the same normalized limiting mean and exponential deviation estimates.

The two leading singular values of the exterior product give the strict bend criterion, including ties.
Concavity of the partial sums of log eigenvalue moduli supplies the lower chords on affine intervals, with the scalar powers \(0,d\) covering the endpoints even for \(d=1\).
Finitely many short lengths, including the unused-letter convention for \(r=0\), can be absorbed in the probability constant.
Summability needs no independence across lengths, and the uniform \(2p\)-moment bound controls the exceptional events in \(L^p\).
Successive differences recover the ordered eigenvalue rates.

### Source checks

I checked and accept [Dobrowolski, Theorem 1.1, p. 484](../../literature/pdf/Dob17.pdf#page=1) for complex polynomials of arbitrary height and [CKMYZ26, arXiv v2, Lemma 5.3, p. 43](../../literature/pdf/CKMYZ26--arxiv-v2.pdf#page=43) over the algebraically closed field \(\mathbb C\).
I checked the statements and their applicability without re-auditing the external proofs.
[Aoun and Sert, pp. 995–997](../../literature/pdf/AS21--journal.pdf#page=2) give the cited almost sure and \(L^1\) results for independent identically distributed increments under the respective second and first logarithmic moment assumptions.
This comparison supplies no step for overlapping windows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1207_v1.md#statement) | All exterior powers, both product conventions, exponential deviations, arbitrary coupling, almost sure and finite \(L^p\) limits, and ordered eigenvalue moduli. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1207_v1.md#argument) | Full proof from logarithmic concentration through the endpoint algebras, simple quotient, closing estimate and interpolation. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Derivation and use of the one-variable vector estimates (4) and (5) with complex coefficients. |
| [Finding](#finding) | [CKMYZ26](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3 on p. 43 of arXiv v2 applied to the irreducible unital image on \(E\) in (13). |
