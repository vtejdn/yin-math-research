---
author: Yin
---

# Independent review of the window cost and the rank at a cut

## Finding

At 2026-12-28T14:15 UTC I found no gap in the full statement and argument of [C2203 v1, initial decision](../../claims/Yin_C_A2203_v1.md#decision-initial).
I reviewed the proposal for Yin in a separate agent context with no role in its development.
I read the fixed proposal, the relevant dependency statements and arguments and the [A0004 contract](../../tasks/Yin_T_A0004_v2.md#contract) without prior review findings, development discussion or author defenses.

The direct product satisfies the cyclic extension hypotheses of C136 with width at most \(h\).
In particular \(b_n=n\nu-d_n\) increases to the finite sum \(E\).
The closed span of all finite-height solutions is invariant under right translation, so its dimension is at least every \(w_n\) and thus equals \(\nu\).
Faithfulness gives density in \(K\).
For integer \(m\ge\max(h,1)\), outputs from the two side intervals are disjoint even at \(m=h\), since the left output ends by \(h-1\).
The restriction rank on the large window is therefore
\[
                d_{2n+m}-2d_n=m\nu+2b_n-b_{2n+m}.
\]
The closed images increase and their union is dense in \(\overline{\operatorname{im}(I_mP)}\), whose projection is the support of \(I_mPI_m\).
For \(T\), splitting a solution at zero gives two solutions exactly on its kernel, so the corresponding finite-window rank is \(2b_n-b_{2n}\).
Normality of the trace gives the two limits without subtracting infinite dimensions.
In each decomposition of the commutator the two off-diagonal ranges are orthogonal and their supports have equal trace by polar decomposition.
This yields the factor two on both sides, also when \(E=0\).

For \(A+Bz\) only the equation at zero crosses the cut.
Both boundary maps have kernel \(\ker T\) on \(K\), so their initial supports there agree.
Composing with \(P\) and multiplying by the adjoint gives the two stated compressions because translation identifies the diagonal blocks at heights \(-1\) and zero.
With \(B=E_{rs}\) the sole possibly nonzero block is \((P_0)_{ss}\) in position \((r,r)\).
Faithfulness of the expectation detects exactly which base projections dominate \(p\).
The finite matrix argument in C158 v2 applies to the rational \(*\)-regular closure since it uses relative inverses and supports over any such subring with the inherited involution.
It gives \(p\) over \(G\) and the finite-window coordinate projections over \(J\).
These latter projections increase to \(Q\) by density, so the rank of each difference from \(Q\) is the corresponding trace difference and tends to zero.

For \(J=U\) both \(J\) and \(G\) fall under A0004.
Under integrality C2201 gives \(E\in\{0,1\}\), forcing the scalar projection \(Q\) to be zero or one.
For a given division expression the pivots of C395 are affiliated units, so their known sizes can be subtracted from the bordered ranks.
With computable complex coefficients and the word problem in \(0'\), the finite power traces still admit certified errors tending to zero using a strict computable norm bound.
The resulting lower bounds for the projection and its complement converge to ranks summing to one, hence compute the trace in \(0'\).
This needs no decision procedure for the domain of inversion.
Under failure C2201 supplies a sparse test with uniformly \(0'\)-computable nonnegative deficits and sum of degree \(0''\).
Its sum is lower semicomputable in \(0'\), so upper semicomputability there is impossible.
By (2) this excludes the stated division membership for the same \(Q\).

I found no missing substantive source input in the reviewed deductions.
I checked the cited project results at their uses and did not re-audit external sources or their full dependency chains.
The finding leaves A0004 and regular-closure membership of the exceptional \(Q\) undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2203_v1.md#statement) | Both rank identities, the single entry, fixed-group equivalences and conditional support conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2203_v1.md#argument) | Whole proof, including both limits, the two decompositions, coordinate supports and computability. |
| [Finding](#finding) | [C136](../../claims/Yin_C_A0136_v1.md#decision-interval-increments) | Interval increments, convergence and summability in the direct product. |
| [Finding](#finding) | [C2201](../../claims/Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Integral case and the single sparse test on the universal base under failure. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Relative inverses, coordinate supports and least dominating base projection. |
| [Finding](#finding) | [C395](../../claims/Yin_C_A0395_v1.md#decision-reviewed-powers) | Rank approximation for actual inversions and extension to computable coefficients. |
