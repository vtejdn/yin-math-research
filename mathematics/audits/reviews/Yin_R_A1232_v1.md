---
author: Yin
---

# Moving logarithmic scales for a stack of free rows

## Finding

At 2026-12-22T16:47 UTC I found the full argument of C1282 v1 sufficient for the asserted nullity and (3), including a positive first defect and an optional final increment.
I performed the initial review as a separate agent for Yin with no role in developing the proof.
I read the statement and argument in the revision registered at 2026-12-22T16:45 UTC, then the dependency passages below and the A0006 v2 contract for scope.
I received no earlier verdict, development discussion or author defense.
I used the cited source inspections at their stated scope without repeating the original literature audits.
This finding addresses the estimate under (1)–(2) and leaves the [determinant questions](../../tasks/Yin_T_A0006_v2.md#contract) outside its verdict.

### Subordination and the logarithmic bound

After a scalar change of basis on an increment, centered matrix entries remain centered and the alternating products have zero entrywise expectation.
The range projections defining \(D_{aj}\) and its initial support belong to the respective amplified factors by functional calculus.
Thus grouping all other summands against \(A_a\) gives the free pair required by C515.
Normalizing by \(m\) preserves the conditional expectations.
BBL21, arXiv v2, p. 8, (3.7) applies to the bounded pair at \((-s+i\varepsilon)I\) with expectation onto \(W^*(M_m(\mathbb C),A_a)\).
At fixed \(s>0\) the norm limit of the expected resolvent is invertible, so the passage to \(H_a\) needs no kernel assumption.

The order bounds of C515 apply to each pair with the same \(C\).
Summing \(I-H_a C^{-1}\) gives \(I-sC^{-1}\).
Hence the traced derivative in (4) uses \(\sum H_a'-(q-1)C'=I\), and the terms in \(m\log s\) cancel at infinity.
The total inverse comparison costs at most \(\mathrm t(C^{-1}(C-sI))\le m\), also for \(q>2\).

### Spectral cutoffs and kernels

The decreasing mass functions have a uniform upper and lower sum gap at most \(2m/N\) on \(N\) equal intervals.
This justifies integration of their ultralimits.
Outside the finitely many limiting exponents the gap on \(I-W(b)\) makes \(W(b)\) bounded below on the low space \(Q\).
Its image has trace \(\mathrm t Q\) by polar decomposition, and the bound on \(Y_aW(b)Q\) divided by that lower bound is still below \(e^{-\epsilon u}\) for each fixed \(0<\epsilon<\delta/2\).
The dimension comparison therefore precedes the limit \(\epsilon\downarrow0\).
The \(q\) negative logarithmic contributions and the \(q-1\) copies of \(-\ell(C)\) leave exactly the negative defect in (5).
The positive logarithmic parts divided by \(u\) vanish by the norm bounds.

For fixed rows, a strict spectral space above any fixed positive threshold for \(|Y_aW_*|\) keeps half that lower bound under norm convergence of the scalar projections.
Thus its trace is bounded by \(r_0(Y_aW(b))\).
The fixed-stack logarithmic limit counts the kernel with coefficient \(-2\), giving the upper bound in (6) with the correct sign.
Restriction to each scalar projection gives the reverse bound, and lower semicontinuity of rank ensures attainment.
For the varying rows the comparison of \(D_{aj}X\) at exponent \(\epsilon/2\) with \(P_aX\) at exponent \(\epsilon\) follows from \(\|D_{aj}\|\le e^{o(u)}\).
An excess of ordinary nullity on an ultrafilter set would select maximizers of one fixed rank there.
Even an excess tending to zero forces limiting defect at least the forbidden value, contradicting (2).

### Scales and triangular assembly

The kernel upper bound on the logarithm forces the defect to be maximal on every open interval between successive cuts, including the end intervals.
The final strict block therefore has only exponent zero, the balanced blocks have a common exponent within each block, and positive defect forces exponent two throughout the first block.
In (7), compressing the inverse comparison to \(P_a\) gives the trace contribution at least \(\mathrm t(P_a)/(1+v)\).
In the balanced case \(sm/v\le mv/(1+v)\) implies \(v\ge\sqrt{s}\), which combines with the condition number bound to give \(\|C^{-1}\|\le e^{u+o(u)}\).
For positive defect the excess above the kernel is at most \((m-\nu_j)v/(1+v)\), also valid for a zero diagonal map.
The terminal estimate follows directly from \(s\|C^{-1}\|\).
The factor \(1/2\) in the resolvent test is valid through \(s\) for the square, hence through \(e^{-u}\) for singular values.

Each output difference projects onto the closure of the range of the corresponding projected new columns.
For \(j\le h\) the rank of \(U_j\) equals the trace of the direct sum of the initial supports, giving density there by faithfulness.
The terminal range may be restricted to the closed image of its stack since no earlier column reaches that block.
Back substitution leaves exactly the first kernel, including the case \(h=0\) where the sole block is injective.
Within its orthogonal complement the constraints cost at most the sum of the target traces.
The two successive lower bounds give \(e^{-2u}\) on each diagonal, with only one bound needed on the terminal block.
The fixed number of substitutions costs at most \(e^{2lu+o(u)}\), strictly below \(e^{(2l+1)u}\) along \(\omega\).
This separates the closed upper endpoint in (3) and retains coefficient one on each single-row term.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1282_v1.md#statement) | All quantifiers, traces, moving scalar flags, tests (1)–(2), kernel and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1282_v1.md#argument) | Whole proof including (4)–(7), all increments and the triangular estimate. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Free pair, resolvent limit, order, traced derivative and comparison used in (4). |
| [Finding](#finding) | [BBL21 U001](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Accepted interior identity (3.7) and its hypothesis match. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative for positive invertible paths used via C515. |
| [Finding](#finding) | [C1274](../../claims/Yin_C_A1274_v1.md#the-triangular-map) | Output placement, kernel and spectral comparison at moving thresholds with finitely many rows. |
