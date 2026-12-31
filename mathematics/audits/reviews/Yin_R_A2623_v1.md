---
author: Yin
---
# A height comparison for matchings with a fixed coefficient matrix

## Finding

At 2026-12-31T00:51 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2641 v1](../../claims/Yin_C_A2641_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the four interfaces below and the original Task contract without development discussion or prior review conclusions.
The argument establishes the rank bound and both comparisons with the stated quantifiers.

### Rank and feasibility

Eliminating the extra diagonal gives the Schur complement \(D+P\operatorname{diag}(u_e)Q=T\), where \(Q\) consists of the original parts of the rows \(q_e\).
The rank of the linearization is therefore \(|E|+\operatorname{rk}T\).
For static choices, pivoting on distinct coordinate rows removes their columns, after which the surviving extra columns remove precisely their distinct row positions.
The remaining coordinate submatrix has integer rank by hypothesis, even if the choices use both rows from some pairs and neither from others.
The dimension formula for the join and meet of the adjoint range projections gives submodularity, and one row adds at most one.

For (3), a combined row contributes only inside the joint adjoint range of its pair.
The tight set induction attains the upper bound among static choices because the selected representatives span the tight set in rank, also after further rows are adjoined.
In the absence of a proper nonempty tight set, contraction by the first independent row consumes at most the available integer slack on each remaining nonempty set.
Sharing the same \(d\) extra independent choices across the lists compensates every deficiency, and discarding them loses at most \(d\) in rank.
This verifies the extension of the numerical argument in C2054.
Deleting an edge with a repeated endpoint loses at most one distinct endpoint, offset by the restored extra pivot, and enlarges the residual matrix.
The resulting maximum over matchings gives the global bound, without assuming that any particular linear combination attains it.
Successive rank increases of one on columns and then on restricted adjoint columns select the residual minor of the required size, including size zero.

### Changes of rows and cycles

On any chosen \(r\)-square the static rank is at most \(r+|E|-|M|+\min(|I_M|,|J_M|)\).
Full rank thus forces both endpoint counts to equal \(|M|\) and the residual square to be injective.
The unit pivots leave precisely \(\ell(D_M)\) for a feasible choice.
The original extra diagonal contributes \(-\sum_{e\in E}\log|a_e|\), and left scaling the unmatched rows restores exactly their terms.
Multiplication on the right by \(L_M^{-1}\) leaves the bottom right block \(I+\operatorname{diag}(v_e)C\), verifying the order and signs in (4).
All cancelled terms are finite by the static hypothesis and C513, including when the remaining factor has full logarithm \(-\infty\).

Replacing row \(f\) by \(R_e\) and eliminating the unchanged identity rows leaves \(C_{ef}\).
The partial inverse identifies the affiliated image with the range projection module, so multiplication by a unit preserves rank by polar decomposition on that module.
The mixed static square has integer rank and full rank gives a finite logarithm by the same coordinate pivots.
Thus each nonzero \(C_{ef}\) has rank one and finite logarithm, precisely the unit condition in C513.
Simultaneous replacements leave \(C_{S,S}\), so an invertible block permits the entire toggle and changes the height by \(\sum_{e\in S}w_e\).

On a shortest cycle of maximum mean, every supported permutation of its vertices has total adjusted weight zero since the source weights are fixed and the potentials telescope.
All its arrows must be tight.
A different successor would close a shorter tight cycle along the original cycle, including the possibility of a loop.
The resulting unique permutation gives a triangular matrix after reordering, since an off-diagonal cycle would give a second permutation.
The unit entries on the diagonal suffice over the noncommutative ring.
Toggling therefore gives a distinct feasible matching, forcing the maximum mean to be nonpositive and strictly negative in the unique case.
The acyclic case needs no toggle.

### Logarithms and applications

After scaling the integer weights by \(|E|+1\), adding at most one per arrow leaves each negative simple cycle strictly negative since its length is at most \(|E|\).
Longest walk weights are finite integers after dropping cycles, and the extra unit forces positive exponent off the zero cycles.
Summing the nonnegative exponents around each zero cycle forces every exponent there to vanish.
Hence \(F(0)=I+\operatorname{diag}(v_e)C_0\).
Normality of \(N\) puts the row Gram sums in the affiliated logarithmic ring over \(N\).
The inverse square root normalizes the augmented row to a bounded row, and its inverse has integrable positive logarithm by spectral calculus.
On the unit circle the character and the diagonal conjugation contribute \(z^{-bw_e}\) and \(z^{d_e-d_f}\) respectively and fix \(B\).
The trace differentiation in C512 applies to this bounded polynomial in any finite tracial algebra.
It requires no countability or random matching hypothesis here.
The regularized boundary trace is constant, and decreasing the regularizer gives the full logarithms even at \(-\infty\).
Cancelling the finite \(\ell(B)\) proves (2) without assuming an invertible constant term.

A finite right side gives rank \(r\) on the square and hence on the full matrix.
The compression estimate in C2423 applies independently of its group determinant hypothesis.
The positive singular measures have equal mass \(r\), so integrating the upper counts against \(ds/s\) above a cutoff and adding the common mass times the logarithm of the cutoff gives the truncated comparison.
Decreasing the cutoff gives (1) whenever \(C_0=0\) and the asserted first inequality also in the finite tied case.
An empty list reduces directly to the chosen static minor, and rank zero gives omitted-zero logarithm zero.
Repeated labels need no independence in the proof.
When the prescribed characters exist, the height advantage over any competing matching is the size of the symmetric difference.
For integral numerical data the determinant of the injective residual minor and all the nonzero coefficients have absolute value at least one.
This is a restricted lower bound for A0006 v2.
It leaves the general tied term and the full Task unresolved.

### Source scope

The checked inputs supply the analytic and algebraic interfaces used above.
The logarithmic ring results are taken as stated in C513, which identifies the Haagerup and Schultz results.
This review did not reinspect external sources or review the other conclusions of those Claims.
The representative selection is proved locally.
C2054 identifies a numerical instance via Gurvits, Theorem 2.7.
For source completeness the general integer rank form of Rado's independent transversal theorem used in the induction still calls for a checked attribution beyond that numerical instance.
The scoped inputs do not establish that bibliographic match.
The local proof resolves the mathematical step independently of this attribution check.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2641 v1 statement](../../claims/Yin_C_A2641_v1.md#statement) | All hypotheses, choices of square and height, rank conclusions, (1), (2) and applications. |
| [Finding](#finding) | [C2641 v1 argument](../../claims/Yin_C_A2641_v1.md#argument) | Whole proof including (3), (4), mixed replacements, cycle selection, bounded normalization and singular measure comparison. |
| [Finding](#finding) | [C512 v1](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Regularized trace differentiation and submean inequality for bounded analytic matrices. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ring, units, multiplicativity, shears, subgroup compatibility, bounded normalization and regularization limit in (2). |
| [Finding](#finding) | [C2423 v1](../../claims/Yin_C_A2423_v1.md#singular-counts) | Dimension argument at (5) for compression of singular counts with summed trace. |
| [Finding](#finding) | [C2054 v1](../../claims/Yin_C_A2054_v1.md#one-marked-letter-in-each-row) | Independent selection from numerical row pairs and the scope of its extension. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omission of zero and scope of the restricted result only. |
