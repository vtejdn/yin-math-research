---
author: Yin
---

# Independent review of the positive integral scalar in C3003 v1

## Finding

At 2027-01-02T02:14 UTC an isolated agent for Yin reviewed the complete statement and argument of C3003 v1.
The reviewer had no part in developing the proof and received the fixed mathematical inputs without prior findings, assessments, development discussion or author defenses.
The proof establishes (1) with a single scalar for all the stated periods.
I found no mathematical gap or missing source in the new argument.
I checked the cited results at their uses, taking the upstream Claims as inputs without a fresh audit of their underlying literature.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) concerns omitted-zero logarithms with the summed matrix trace.
The comparison here uses probability traces and leaves the lower-bound questions open.

### Positive maps and integral coefficients

In the adaptation of [C1190 (3)](../../claims/Yin_C_A1190_v1.md#statement), conjugation cycles the three summands of \(R_n\), and the abelian base commutes with them.
For the row \(W=(u^i p_n^{1/2})_{i=0}^2\) one has \(WW^*=I\) and \(\phi_n(D)=WDW^*\) because the entries of \(D\) commute with the second group factor.
Thus order bounds pass to \(\phi_n\), while centrality gives
\[
        \Phi_n(D)=\sum_{i,j} u^i r_0^n u^{-j}D_{ij}.
\]
This formula preserves integrality even though \(p_n\) involves division.
The [product law](../../claims/Yin_C_A1190_v1.md#independent-copies) and atomless marginals give a unique maximum almost everywhere, so the bounded ratios converge in trace \(L^2\) to its indicator for site zero.
The three translates partition the identity and have trace \(1/3\).
In the matrix-unit product \(p u^{k-j}p\) vanishes for \(j\ne k\) since \(0<|k-j|<3\).
Off-diagonal units have zero trace by orthogonality of their left and right supports.
Hence the product trace gives the required normalized matrix trace, and only the limiting map needs to respect products.

### The separating probabilities

The [placements in C3002](../../claims/Yin_C_A3002_v1.md#sparse-placements-on-a-cycle) clear the denominators \(2,3,5\).
Pairing opposite signs gives \(\sum_i D_i=0\) and \(\sum_i D_i^2=2\cdot30^2\sum_j A_j^2=3600|\mathcal E|I_3\).
This yields the stated \(c'\), and the half-difference of the paired squares before normalization is \(3600A_j\).
The distinguished sector has probability \(1/m\), and each other shift hits at most one listed residue by uniqueness of the ordered differences.
These are precisely the hypotheses of [C3001](../../claims/Yin_C_A3001_v1.md#allowing-other-summands) with \(J=I\) and \(\lambda=3600/c'\).

Both normalized tuples sum to \(mI\), so the bound \(4Rm\) on the grid directions of [C3002](../../claims/Yin_C_A3002_v1.md#testing-only-means-with-rational-weights) holds independently of the ordinary dimension.
The fourth difference of \(2F\) divided by \(4!u^4\) recovers \(-\mathcal Q/4\) up to \(O_{R,m}(u)\).
Interpolation therefore gives positive separation for sufficiently small rational \(u\) in the prescribed neighborhood.
Block sums approximate convex combinations by dimension weights, and the tested log spectra are uniformly bounded.
Thus [rational approximation of the separating normal](../../claims/Yin_C_A3002_v1.md#one-signed-comparison) retains a strict margin.
The uniform coordinate vanishes, allowing adjustment to coefficient sum zero.
The common positive and negative mass is nonzero, so division gives rational probabilities, preserves a positive gap and cancels any test-independent centering.

### Fixed interval and limits

With [C2964's group](../../claims/Yin_C_A2964_v1.md#a-single-presentation), the [cyclic extension argument](../../claims/Yin_C_A3000_v1.md#passing-to-two-relative-matrices) applies to both finite bases.
The shift quotients are infinite cyclic, and the base commutations and conjugations give finite presentations.
Each summand in \(Y_n\) dominates \(90I\) by commuting positive factors, ensuring a bounded regular inverse.
Translation sends \(i\) to \(i-j\), and all \(B+m-1\) needed coordinates remain distinct.
The common subgroup acts regularly on each right coset, preserving moments and norm, and its embedding preserves the coefficient \(\ell^1\)-norm.

Centrality of \(M^nR_n\) in this subgroup suffices for cancellation in the normalized squares.
For fixed \(q\), bounded convergence of the powers of the ratios and trace \(L^2\) convergence of the maps give the stated limit with norm bound \(90B\).
For every maximizing \(h\), the choice \(j=\max(0,-h)\) includes the maximizing term.
Hence the mean of squares is at least \(900I/m\), including at the endpoints.
Polynomial approximation on the common spectral intervals gives convergence of inverse square roots and then of normalized mixtures.
Apply [C2998 (3)](../../claims/Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments) at finite \(n\), using the [positive congruence identity](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
The mixture stays above \(m\min_i p_i>0\), so its trace logarithm converges even where individual limiting letters vanish.

The \(qm\) interior sectors comprise \(q\) full periods with the correct trace.
If \(C\) bounds the absolute tested volumes by the weight bounds, the error in the signed comparison from the remaining sectors is at most \(4C\cdot 2(m-1)/(qm+2(m-1))\).
Choosing \(q\) first and then \(n\) makes the two losses together smaller than \(\eta\) out of \(2\eta\), uniformly in the competitor and independently of \(L\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3003 v1 statement](../../claims/Yin_C_A3003_v1.md#statement) | All group, scalar, period, probability, centering and uniform comparison assertions. |
| [Finding](#finding) | [C3003 v1 argument](../../claims/Yin_C_A3003_v1.md#argument) | Entire proof, including the cited interfaces, matrix units, positivity, integrality, separation and ordered limits. |
