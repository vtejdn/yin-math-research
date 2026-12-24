---
author: Yin
---
# Generic rank for commuting copies over the coefficient center

## Finding

At 2026-12-24T01:25 UTC I independently inspected the full statement and argument of [C1533 v1 through its initial decision](../../claims/Yin_C_A1533_v1.md#decision-initial) of 2026-12-24T01:24 UTC for Yin.
I worked in isolation from proof development, with the fixed proposal, mathematical prerequisites and applicable rules.
I received no proposer discussion, defense or previous finding on this proposal.
I checked the cited arguments before consulting the reviews of the prerequisites at the invoked interfaces.
The proof establishes (3) as a sufficient condition for (2), the polynomial rank identity (4) and the rational assertions as stated.

### Central bounds and copies

Applying C1505 (6) at any scale above \(\|T_i\|\) gives the common support bound, also when the norm is zero.
If (2) fails, there are disks of radii tending to zero carrying mass at least \(a>0\), so each must meet this compact support.
Along a subsequence they lie in disks of radii \(r_n\downarrow0\) about a fixed limit center \(w\).
The potential there is at most \(a\log r_n+\log(1+\|T_i\|+|w|)\) for \(r_n<1\), contradicting (3) even when the central projections vary.
The tests in C1530 (2) give such a finite lower bound separately at each \(w\), including polynomial roots by the prescribed root values.

For a central partition the weighted product state evaluates a simple tensor as \(\tau(m\prod_{j,i} b'_{ji})\), where \(b'_{ji}\) averages \(E_M(a_{ji})\) on the partition.
The averages are uniformly bounded by the factor norms and converge in trace square norm under refinement.
Telescoping thus gives (5) for any finite list, including the products testing positivity and the left and right multiplication bounds.
The commuting right action is cyclic on the quotient, so the trace vector separates the generated left algebra.
Each factor retains its faithful normal trace.
For each factor map \(\pi\) and bounded increasing net of positive elements \(x_\alpha\), the difference \(\pi(\sup x_\alpha)-\sup\pi(x_\alpha)\) is positive and has trace zero, so it vanishes.

For one copy, commutation puts every word, including its adjoints, in the order required by (1).
Thus (5) preserves its inner products with the coefficients included, also for \(b=1\) when (1) is automatic.
The unitary on the resulting trace Hilbert spaces intertwines the left representations, giving a normal isomorphism fixing \(M\).
Spectral truncation and continuity in measure extend the identification to affiliated products, with ranks preserved by the support traces.

### Joint law

The maps given by \(p\) into and out of the reducing corner intertwine the coordinate with its compression.
C1505 (3) in both directions identifies the corner projection with \(pP_i(B)\), so its inherited trace is \(\tau(p)\mu_{i,p}(B)\).
Testing on the spectral projection above \(\delta(\epsilon)\) therefore bounds the positive central expectation by \(\delta(\epsilon)I\).
The single-coordinate splittings persist under the embeddings by uniqueness and preservation of the corner singular laws of all shifts.
The projections from distinct positions commute, so their meet in C1510 (1) is their product.
Formula (5) now gives the rectangle inequality, which extends by finite disjoint unions and monotone limits of the two finite measures.

The inequality passes to marginals by leaving unused coordinates unrestricted.
Induction applied to one nonzero coefficient excludes the identically zero specialization almost surely.
Projection of the polynomial zero set restricted to a compact piece of a cell is closed in the other variables by compactness.
Thus each cell event is Borel after the countable union and the exclusion just described.
Disjoint cells count each distinct root at most once.
The sum of their event probabilities is at most \(d\), giving the bound \(d\delta(\epsilon)\) even for a degree drop or a nonzero constant specialization.

### Ranks and inverses

Scalar evaluations separate polynomials in the span of the monomials, so the evaluation determinant is a nonzero scalar polynomial.
C1511 (3) applies before any inversion.
Its Brown law gives no mass to zero, forcing a zero kernel by invariant-corner additivity and full final support by finiteness.
The affiliated inverse commutes with the entries, validating the adjugate formula.
The evaluation entries commute with all affiliated coefficients by truncation.
Consequently C1512 (3) and (4) place both \(D_s\operatorname{rk}P(T)\) and \(D_s\rho\) between \(\operatorname{rk}F_s(P)-m(D_{s+d}-D_s)\) and \(\operatorname{rk}F_s(P)\) in its notation.
Dividing by \(D_s\) makes the difference tend to zero, with zero error for \(d=0\).

The translation bound and almost sure scalar maximality in C1512 use no independence between the present tuple and \(M\).
One defined substitution forces full generic rank for every polynomial matrix testing a successive inverse.
All these ranks hold at \(T\) and on a common conull scalar set since the list is finite.
Eliminating the invertible block \(L\) leaves \(uL^{-1}v\), proving definedness inductively and giving the final rectangular rank by subtracting the size of \(L\).
The scalar maximum is attained since the joint law of one copy itself qualifies.

### Source scope

I found no missing source input at this scope.
I used the tracial construction in C844 with the [recorded GNS reference](Yin_R_A0798_v1.md#finding) and checked the Brown conventions against [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002).
This inspection covers the prerequisite interfaces, without a new audit of the original source proofs or a Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1533_v1.md#statement) | All hypotheses, fixed scalar criterion, rectangular polynomial ranks, rational domains and maxima. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1533_v1.md#argument) | Entire proof from compact support through the construction of copies, joint zero sets, interpolation and block inverses. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Bounded left and right actions, separating trace vector and identification by joint moments. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Support bound, projection membership and covariance, invariant kernel mass. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Finite joint Brown probability and rectangle meets. |
| [Finding](#finding) | [C1511](../../claims/Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Scalar polynomial pushforward for the evaluation determinant. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Translation bound, scalar maximality, evaluation inequalities and affiliated rational realizations. |
| [Finding](#finding) | [C1530](../../claims/Yin_C_A1530_v1.md#decision-reviewed-central-tests) | Finite central partition averages and comparison of the potential hypotheses for rank. |
