---
author: Yin
---

# Independent review of the transpose bound from simultaneous column agreement

<a id="finding"></a>
## Scope and verdict

At 2026-12-26T05:30 UTC an isolated reviewing agent for Yin independently checked the full statement and argument of the [26 December candidate](../../claims/Yin_C_F0556_v2.md#decision-joint-candidate).
The reviewer took no part in development or revision and received the fixed candidate, its necessary inputs and the review instructions without prior findings or proposer discussion.
No earlier review was used.

**The implication is proved at the stated scope**, including zero error, the deterministic change of coordinates and the jointly measurable area assertion.
I found no remaining gap in this argument.
I checked the cited results at the interfaces used below, without repeating the full proofs of their prerequisites.
The test assumes the existence of the stated witnesses whenever it draws its conclusions and leaves the general planar convergence question open.

### Frozen data and the two projections

Use the fixed-point part of the phase theorem with \(a/2,\delta/2\).
Its construction permits the main cells to be made smaller than \(n/100\) before choosing the auxiliary cells and \(\beta\).
The auxiliary fraction is smaller still.
Hence \(h,\rho\) can be fixed independently of \(K\), even though the cap constant below can depend on \(K\).
There is a single independent \(C\) for the list at each point.
The split at \(K\) uses only independent data, and the rank test on \(C\) can be imposed there.
Both \(U_0 F=UF-C_1F\) and \(V_0G=VG+C_1^{\mathsf T}G\) have range in \(W_0\).

For each enumerated \(B\), the added space for the second projection uses only \((V_0)_{I,B}\).
All random entries in this block meet \(I\) even after transposition.
Together with \(W_0\) they are available from the allowed exposure at \(I'=I\cup Q\).
At \(x_i=P_{ii}\) the top block annihilates \(F\).
The bottom block applied to \(F\) equals
\[
       P_2(V_0)_{I,B^c}(PF-G)_{B^c}
\]
because the projected \(V_0G\) and all columns indexed by \(B\) vanish.
This proves (5) with no bound on the error on \(B\).

### A common normalization

The candidate's \(\theta=1/1000\) and \(\rho<1/1000\) give \(|J|\le 0.012 n\).
Thus (1) makes every eligible Gram matrix positive definite and bounds the inverse square root by \(M_n\).
For a normalized column \(y\), extend \(y_{J^c}\) by zero.
Its norm is one, so leakage bounds its \(X\)-image off \(J_1\) by a constant and its \(C_0\)-image has norm at most \(K\).
The removed space contains the \(W_0\) output and the contributions of \(X\) on \(Q\) and \(C_0\) on \(J\).
Consequently the distance in the large-entry test for \(A_0=J\) is bounded by the leakage constant plus \(K\).
The dimension removed plus \(|J|\) is at most \(2|J|+(4\rho+\theta)n<n/10\).
For prescribed \(J,J_1\) this space uses only the entries meeting \(Q\) and independent data.
Enumeration costs a fixed exponential factor and avoids conditioning the fresh rectangle on the minimizing set or on the larger exposure at \(I'\).

At order \(k=\lfloor\theta n/(2h)\rfloor\) the union of the exceptional sites for the \(h\) columns has at most \(h(k-1)<m\) members for large \(n\).
Take a further erased site \(l\) outside that union.
Replacing \(l\) in \(J\) by any \(i\in J^c\) and multiplying the new Gram matrix on both sides by the old \(T\) gives
\[
  1\le\det(I_h-Z_i^* Z_i+Z_l^* Z_l)
       \le \exp(\|Z_l\|^2-\|Z_i\|^2).
\]
The first inequality uses minimality and the second uses \(\log u\le u-1\) on positive eigenvalues.
This bounds every retained row by \(\sqrt h\,C'/\sqrt n\) with the same right change of basis.

### Rank, accuracy and coordinates

The frozen test allows the adaptive \(E=J^c\subseteq (I')^c\), with covariance \(I_h\), any fixed lower fraction such as \(1/2\), and zero residual modulo \(W_0\).
The polynomial matrix has \(2|I|\) rows, degree at most one and \(n\) complex variables.
The original list and enumeration of \(I,B\) fit its list bound.
Right multiplication in (5) costs at most \(M_n\).
At the resulting positive scale \(r\), the count with threshold \(\ge r\) controls \(\nu_r\).
At zero residual every positive scale applies simultaneously, so decreasing the threshold recovers the full rank.
Restoring the two output projections costs at most \((3+4)\rho n\) in rank, giving total excess above \(|I|\) bounded by
\[
             (11\rho+1/h+\beta/10)n<\beta n .
\]
The scale multiplier \(n^3(n^2+K)M_n\) is subexponential, so the phase test applies at \(r\le e^{-an/2}\) and its deterministic multiplier can absorb this factor.
Restoring \(-C_1^{\mathsf T}Z_n-Z_n C_1\) costs at most \(2\rho n\) additional singular values, within the remaining \(\delta n/2\).

In the original coordinates the two output ranges lie in \(D_n^{-1}W'+D_n W'\), covered by decreasing the allowed fraction once.
The error becomes \(D_n(G'-P'F')\), and \(P-zZ_n=Z_n(P'-zI)\).
All row restrictions preserve their singular values under the row phases.
The stated two-sided unitary identity for \(V'-U'\) then gives the claimed conclusion with the original law's gauge.

### Area and coupling

I checked and accept Coste's Theorem 2.6 in the October 2002 text, printed p. 28, for real first-order formulas with parameters.
I checked the statement and its application here without auditing the underlying projection theorem.
At each size represent the subspaces by orthogonal projections and enumerate finite set choices.
The singular value tests admit real formulas using unitary diagonalization of the Gram matrices.
Quantifying the real and imaginary parts of the witnesses, including the scalar \(z\), thus gives a Borel failure test even for unbounded \(F,G\).
No measurable selection of those witnesses is needed.

Joint measurability of the given data makes this test product measurable.
Measurability in the sample at each fixed point alone would not justify Tonelli.
For the common array and deterministic bounds the fixed-point estimates are uniform over admissible data, with the norm and rank tests intersected with failure.
Integrating and summing over sizes and the finite sheets gives a finite expected sum of exceptional areas.
Finally \(\mathbb E\|X\|_{\rm HS}^2=n-1\) bounds the probability of failing the common norm test by \((n-1)/n^4\).
Both summability arguments allow arbitrary coupling across sizes.
This uses only the fixed-point conclusions of the probabilistic inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0556_v2.md#statement) | All witnesses, zero and positive scales, original and conjugated coordinates, jointly measurable planar families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0556_v2.md#argument) | Constant choices, truncation, exposure, projections and residual. |
| [Finding](#finding) | [Cap](../../claims/Yin_C_F0556_v2.md#cap) | Common erasure, normalized columns, exterior distance and row exchange. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0556_v2.md#rank) | Simultaneous tests, restored ranks, thresholds, gauge and area summation. |
| [Finding](#finding) | [Model](../../tasks/Yin_T_F0013_v2.md#input-model) | One zero-diagonal array, independent upper entries, normalization and (L-off). |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and arbitrary coupling only. |
| [Finding](#finding) | [Phase fitting](../../claims/Yin_C_F0554_v1.md#statement) | Fixed-point test for the bounded independent drift and original laws. |
| [Finding](#finding) | [Cells](../../claims/Yin_C_F0554_v1.md#argument) | Order of choices and simultaneous size restrictions. |
| [Finding](#finding) | [Frozen test](../../claims/Yin_C_F0552_v1.md#statement) | List, allowed exposure, covariance, residual and parameter cost. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | First input estimate for zero-extended scalar columns. |
| [Finding](#finding) | [Large entries](../../claims/Yin_C_F0547_v1.md#exterior) | Test (8) at the reduced order statistic with the stated dimension budget. |
| [Finding](#finding) | [Exchange](../../claims/Yin_C_F0547_v1.md#frame) | Gram determinant inequality for swapping one erased row. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 and finite-dimensional Borel failure sets. |
