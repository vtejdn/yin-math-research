---
author: Yin
---

# Independent review of the splitting at a singular threshold

## Finding

At 2026-12-30T06:29 UTC I independently reviewed the full statement and argument of the uncommitted 2026-12-30 revision of [C2516 v1](../../claims/Yin_C_A2516_v1.md#statement).
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed claim, the relevant mathematical passages of its four project dependencies and the two cited pages of BL00, without prior findings, proposer discussion or later arguments.

The proof establishes (1) with the stated dependence and with a possibly different redistribution at every \(r>0\).
In the extension to measure closures the \(Z_i\) belong to those closures and may be unbounded, as is necessary when \(F\) is unbounded.
The proof gives bounded \(Z_i\) for polynomial data and also when \(N_F(r)=0\).
I found no unresolved mathematical step in this scope.

### Coefficients and weights

The number of shared cosets is at most \(\binom h2 b\), and the columns for a single coset span precisely the allowed changes there.
Distinct cosets are orthogonal after applying \(E_K\) to their cross products.
Right division by one element of \(H_i\cap xKy^{-1}\) injects this set into \(H_i\cap xKx^{-1}\), even for a label \(y\) on an unshared coset.
Pairing \(I-A_i\) with a matrix unit times a group unitary bounds each coefficient by \(\mathrm t(I-A_i)\).
This proves (2) uniformly and gives finitely many coordinates for (3) on each polynomial input.
The \(K\)-bimodule identity then annihilates all zero-sum directions of the weighted coefficients, giving their equality even on multiple overlaps.
The empty list leaves \(Z=uX\).

For (4) a two-sided order ratio \(\lambda\) between contractions bounds their norm difference by \(\lambda-1\).
The shifted inversions contract this excess by \(1-\beta\) uniformly on bounded sets of stacks, proving convergence, uniqueness and continuity without needing a uniform \(\beta\) over all inputs.
Subgroup expectation preserves the chosen coordinates and the trace, so the countable subgroup argument really gives a compact convex image even for uncountable \(G\).
The rescaling before (3) depends only on the coordinates and keeps the inverse uniformly bounded.
At a fixed point the returned weights realize the chosen coordinates, and a trace deficit greater than \(\alpha\) would force \(u=0\) and hence zero deficit.
Strictly smaller deficit forces \(u=1\).

### Separation and counting

The two conditional squares in (5) follow by multiplying the inverse equations by the corresponding square roots.
Each summand on the \(K\) side is dominated by \(I-B\), so C2159 (1) applies to each supported \(S_i\).
For \(p_i p_l\) the middle expectations in C2156 (6) are Fourier restrictions to \(H_i\cap H_l\).
Their norms are bounded by a constant times the respective traces, whose sum over all cuts is at most \(2e\).
Thus \(J^*J\) on the direct sum corner lies between \(I/2\) and \(3I/2\) for small \(\alpha\), giving the lower bound on \(\|D\|_2^2\).
Commuting the inverse Gram matrix past \(A^{1/2}\) in (7) costs \(O(\sqrt e)\) since its difference from the corner identity has this norm bound.

The error in moving \(R\) across the pairing in (8) is therefore \(O(e\sqrt\rho)\).
The diagonal pairings vanish because \(RD_i\) and \(L_i\) have left ranges in \(p_i\) and \(I-p_i\), respectively.
For a shared coset the compression of \(p_i\) to \(xK\) is unitarily equivalent to \(E_K(x^{-1}p_i x)\), with norm \(O(\mathrm t p_i)\).
The restriction of \(RD_i\) consequently costs at most \(c\sqrt{\mathrm t p_i}\|D_i\|_2\) in Hilbert norm.
Summing against \(\|L_l\|_2\) on at most \(b\) common cosets per pair gives (8) by Cauchy–Schwarz and hence (9).

In (10) the small part pairs against rank at most \(2e\), while \(W_1=W-W_0\) has bounded norm and rank at most \(a\).
Both \(D\) and \((I-R)L\) have range in \(P\), giving the combined rank bound in (11).
Right multiplication by \(Q\) preserves each left \(K\)-coset, so the common Hilbert space matrix \(UQ\) agrees with \(U_iQ\) throughout \(\Omega_i\).
Its pairing with \(LQ\) counts the squared norms of \((I-p_i)S_iQ\) because \(p_i\) commutes with \(A_i\).
Thus \(\rho_Q-e\le\sqrt{\rho_Q}\|LQ\|_2\), which gives both the absorption for \(q\) and the deficit estimate for \(I\).
Choosing \(\alpha\), then \(\epsilon\), then the upper bound on \(a\) forces \(u=1\) in the small-count case.
The two inverse square roots cost at most \(2\) together off the cuts, and C1867 counts discarded rank with the strict upper threshold, including atoms.
The bound \(hn\) in the other case and rescaling by \(\epsilon/r\) preserve uniformity.

### Measure closures and sources

For positive count the approximation errors consume at most \(N_F(r)\) in total at level \(r/h\), giving the factor \(2C+1\) after restoring them.
For zero count the proof of C2161 (5) uses only the individual coloring, with no further group assumptions from its inverse problem.
The small left cuts give a bounded left inverse for addition by the same product estimate as (6), valid also when applied to the cut column in the affiliated ring.
This yields bounded right cuts of each input and hence the claimed support by C2161.
The equal division uses at most \((h-1)b\) corrections per index, so the polynomial constant can already include \(2\sqrt d+(h-1)b\).
With trivial first subgroup each shared coset supplies just one neighbor per first vertex.
C2159 (2) thus applies to differences of the bounded cut corrections on their finite union, giving individual coset limits in measure and preserving their zero sum.
After translation the limits lie over \(K\) by completeness for its trace, which agrees with the ambient trace there.

I verified the external input in the UCF typescript of BL00 on pages 7 and 205.
Theorem 8.1.3 covers a continuous self map of a nonempty compact convex subset of a finite-dimensional real Euclidean space, including the coordinate image times the interval.
I accepted this theorem without reviewing its proof and found no missing source for the steps inspected.
This finding covers the cited project interfaces and their uses here, without assessing the other conclusions of those materials or completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2516_v1.md#statement) | All coloring and overlap hypotheses, strict counts, uniform constants, threshold-dependent zero-sum changes and both classes of inputs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2516_v1.md#argument) | Entire construction (2)–(11), choice of constants, rescaling and both cases of passage to measure closures. |
| [Finding](#finding) | [C2159](../../claims/Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Conditional norm estimate (1) for bounded matrices and continuity from (2) on a finite union of left cosets. |
| [Finding](#finding) | [C2156](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Coloring (1) and the conditional estimate (6) applied to products of the left cuts in both arguments. |
| [Finding](#finding) | [C2161](../../claims/Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Bounded cuts (5), right stability and support of bounded members under the coloring alone. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Strict counts by least discarded trace rank for rectangular affiliated matrices with summed diagonal trace. |
| [Finding](#finding) | [BL00](../literature/BL00/readme.md#yin) | UCF typescript, Euclidean space on page 7 and Theorem 8.1.3 on page 205, statement and applicability only. |
