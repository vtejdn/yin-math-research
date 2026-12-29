---
author: Yin
---

# Independent review of the Chebyshev diagonal form and simultaneous transport

## Finding

At 2026-12-29T19:59 UTC I independently checked for Yin the entire statement and argument selected by [C2434 v1, initial decision](../../claims/Yin_C_A2434_v1.md#decision-initial).
I worked in a separate context without participating in the proof's development.
I received the fixed proposal and checked its cited inputs at their uses without reading development discussions, author defenses or prior reviews of this proposal.
I found no mathematical gap in (1)–(3), including the uniformity assertions.

**From the companion to constant coefficients.**
At \(n=1\) the diagonal blocks in (4) are \(X^2-2I,-2I\), and at \(n=2\) they are \(X^3-3X,-X\).
The off-diagonal blocks are opposite copies of \(C_n(X)\), and \(V+V^{-1}=\operatorname{diag}(X,X)\) propagates the identity.
Each block has squared coefficient sum at most \(4k\), including at the spectral endpoints.
Thus C2040 applies in size \(2k\) with \(b=16k\) and positive exponents \(n-1\) for \(n\ge2\).
Its polynomial case gives the first power of \(V^2-I\) even when singular.
For \(n=pm\), the exponent is \(p(m-1)+(p-1)\), so the coefficient absorbs a left factor \(g^{-1}\) and a shift by \(-1\) in the exponential polynomial.
The nonzero bases permit this shift.

Taking a common multiple of the witnessing exponents merges exactly those directions with equal powers at some positive exponent, with inverses included in the test.
Two coincidences \(g^m a=h^m b\) at different indices would give equal powers by right division.
The separated coefficients therefore take finitely many integer values on the tail.
Their monic shift recurrences determine each next value from a finite state, so restriction to multiples of a common period gives constant matrices.
Separation still applies after adjoining the finitely many labels from the recurrence products.
It gives \((g+g^{-1})B_g=B_gS_1\) in that order, allowing backward continuation, and evenness then pairs the coefficients.

**Coordinates and spectrum.**
At zero the inverse pairs give the integral matrix \(P=B_1/2\).
The Cesàro means of the cosine sequence are bounded by two and converge to zero except at spectral value \(2\) of \(S_1\), where they equal two.
Spectral calculus gives strong convergence of the averages, while powers of each infinite-order direction vanish weakly on the regular space.
Thus \(P\) is an orthogonal projection.
Its integral diagonal identity coefficients force it to fix or kill each coordinate vector and all its right translates.
Separated supports give orthogonality for the inner product \(\mathrm t(B^*D)\), and only \(2P\) contributes to the eventual trace of \(S_{2m}\).
The resulting squared coefficient sum over inverse-pair representatives is \(k-\mathrm t(P)\).
By (6) exactly \(k-\mathrm t(P)\) positions require the coefficients to sum to one.
Equality forces a single unit at each of these positions and zeros elsewhere.
For any period in (1), an infinite-order direction acts by bilateral shifts on its cyclic cosets, giving an atomless cosine law, whereas a finite-order direction has finite spectrum.
The finite fibers of \(C_p\) preserve the pure point subspace in both directions.

**Uniformity and transport.**
Integrality bounds the template length by \(4k\), and right cosets give copies of the regular action of the generated subgroup.
Normal subgroup failures, unequal collected coefficients and strict norm violations all have finite witnesses.
For the norm, rational finite vectors suffice and their squared norms before and after applying the template can be compared exactly.
Success at one positive index is likewise a finite test in the marked quotient and extends to all multiples by composition.
An uncovered sequence would follow by diagonal extraction if every finite cover test failed.
This proves termination without a word problem oracle.

After killing finite orders, an infinite-order direction permits at most \(b\) collisions for a fixed label on the left, while a trivial direction doubles its coefficient.
Among \(3b+1\) indices at least \(2b+1\) survive, so two share a right label and sign.
Left division cancels that label and yields (2) at their difference \(1\le r\le3b\).
Taking \(q=\operatorname{lcm}(1,\ldots,3b)\) works also for the diagonal cosine entries, so each direction squared centralizes every other \(q\)-th power.
The \(2q\)-th powers therefore commute and retain transport.
In the torsion-free case \(b=\max(2,4k,B)\) suffices for a given entry bound \(B\), independently of the family size.
Path products transport each generator up to sign, so every changed label normalizes \(H\) and fixes each sum \(h_i+h_i^{-1}\) by conjugation, proving (3) and centrality.

**Sources and limits.**
C2040 supplies the expansion at its stated polynomial interface.
C2426 supplies the selfadjoint interval setting as motivation only.
I found no additional substantive source input requiring verification in this argument.
This review covers neither the underlying proofs of those Claims nor completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2434 statement](../../claims/Yin_C_A2434_v1.md#statement) | All of (1)–(3), the pure point projection, torsion and uniform index assertions. |
| [Finding](#finding) | [C2434 argument](../../claims/Yin_C_A2434_v1.md#argument) | Whole proof from the companion to the simultaneous change of coordinates. |
| [Finding](#finding) | [C2040](../../claims/Yin_C_A2040_v1.md#decision-reviewed-commuting-multiplier) | Application of (2) to the original polynomial multiplier and the residue used for (5). |
| [Finding](#finding) | [C2426](../../claims/Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Selfadjoint interval setting in the introduction only. |
