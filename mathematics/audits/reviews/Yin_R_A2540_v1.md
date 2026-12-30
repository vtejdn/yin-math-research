---
author: Yin
---
# Inverse rounding after adjoining a positive scalar

## Finding

At 2026-12-30T14:57 UTC I independently checked the entire statement and argument of [C2561 v1](../../claims/Yin_C_A2561_v1.md#statement) for Yin.
I had no role in the proof's development.
I worked in isolation from the fixed mathematical text, the contract and the specific inputs below, without prior findings or development discussion.
The argument establishes (1)–(3), including the uniformity in the ambient embedding, finite width and choice of the right factor.
I found no mathematical gap.

The three squared factors give the coefficient bound \(4+4+9\), and their values at the identity give augmentation one.
The torus symbol has no zero, and the zero mean of \(2\log|1-e^{iu}|\) gives the lower logarithmic bound even at the integrable singularity of the comparison function.
On the nearest-root cells the scaled displacement \(s\) lies between the midpoints to the adjacent roots.
There are just two such scaled interval shapes, with a single simple zero of \(2\cos(nt)-1\) on each.
The distance inequality in the proof therefore gives two-sided comparison with \(d_j^2+u^2+s^2\), uniformly through the cell boundaries.
For \(A=a_n^{-1}\), this yields the cutoff \(A\ll n^2\) and at most \(O(n/\sqrt T)\) contributing cells for \(T\ge1\), since a nonempty count forces \(n/\sqrt T\) bounded below.
In each such cell the set \(\{A>T\}\) has area \(O(1/(nT))\) since \(dt=ds/n\).
Integrating the tail against \(ds\) and \(2s\,ds\) up to the cutoff gives \(O(1)\) and \(O(n)\), respectively.
The rectangle of scaled half-width \(1/n\) in a closest cell fits even for \(n=2\), has area comparable to \(n^{-3}\) and gives the matching second moment lower bound.
Right cosets preserve the regular spectral law, including after any further embedding.

For \(\alpha I\le WW^*\le\beta I\), compressing the order inequalities on both sides by either spectral part of \(A\) requires no commutation with \(W\).
The lower bound gives \(\|qAW\|_2\gg q\sqrt n\).
The tail estimate gives \(\|Z_0\|_2\ll qT^{1/4}\) and \(\tau((Z_1Z_1^*)^{1/2})\ll qT^{-1/2}\).
For each entry \(b\) of \(Z_1\), \(bb^*\le Z_1Z_1^*\), so trace duality and square root monotonicity bound every coefficient of \(b\) by this same last trace, independently of width.
Taking \(T=C_\beta q^2\ge1\) makes that bound at most \(1/2\).
Integrality and Parseval then give \(\|F\|_2\le2\|F-Z_1\|_2\), hence (2) with the stated \(q^{3/2}\) error.
For \(q\le c_1 n\) this error is absorbed at sufficiently small fixed \(c_1\), and for \(q>c_1 n\) the dilation alone costs at least \(c_1\sqrt n\).
The scalar upper bound uses \(q=1,F=0\), for which the logarithmic error is at most \(2\sqrt\beta\,\tau(A)\) by \(AWW^*A\le\beta A^2\).

The new group is torsion-free by cyclic reduction.
The integral shear preserves positivity and bounded invertibility by congruence, and its augmentation is the identity.
Putting the last coordinate first makes the shear upper triangular with identity diagonal blocks.
The bounded triangular formula and multiplicativity give (3) after multiplying the normalized logarithm by \(k+1\), with no kernel correction.
The entrywise coefficient sum of the added term is at most \(17(2k+1)^2\).
Each word \(g_i^{-1}y g_j\) uniquely selects the indicated row and column, including either missing outer letter, and cannot occur in \(X\).
The resulting negative matrix units send any vector with a nonzero coordinate onto multiples of every coordinate vector, as required for both dimension tests.
Finally \(RS^{-1}=e^*\) and \(e^*S^{-*}=e^*\), so the projected right factor retains both order bounds.
The integral row \(RF\) is admissible and left multiplication by \(R\) costs at most \(2k+1\) in the \(L^2\) norm for the summed trace.
Thus the lower estimate survives the infimum over all rounding matrices with constants independent of \(X\).

The scalar circle computation and the recorded bounded specialization of HS07, Proposition 2.24, equation (2.60), with bounded multiplicativity suffice for the cited proof inputs.
I checked their application here and found no missing source input in this scope.
I did not re-audit the original source proofs.
C2541 and C2559 supply comparison conditions only.
For the enlarged matrix the lower bound on \(q+\eta\) makes its logarithmic cost exceed any finite threshold chosen after \(X\), while the change in determinant logarithm belongs to \([0,\log17]\).
This tests the trace square error on the enlarged input only.
It leaves the general multiplier and logarithmic error questions open and does not settle either lower-bound question of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2561_v1.md#statement) | All hypotheses, estimates, quantifiers and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2561_v1.md#argument) | Whole proof, including both inverse moments, uniform rounding and the enlarged matrix. |
| [Finding](#finding) | [Circular means](../../claims/Yin_C_A1519_v1.md#circular-means) | Unit-circle equality case used for the logarithmic lower bound. |
| [Finding](#finding) | [HS07 bounded formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinant and multiplicativity for the invertible factors. |
| [Finding](#finding) | [Trace weights](../literature/HS07/Yin_U001.md#block-trace-weights) | Conversion from normalized block logarithms to the summed trace. |
| [Finding](#finding) | [C2541 statement](../../claims/Yin_C_A2541_v1.md#statement) | Both dimension conditions in (1) only. |
| [Finding](#finding) | [C2559 rounding estimates](../../claims/Yin_C_A2559_v1.md#what-the-estimate-with-a-multiplicative-constant-implies) | Comparison with (2) and (3), including the infimum and width distinction. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace and complexity conventions and limits of the consequence for the original questions. |
