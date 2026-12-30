---
author: Yin
---

# First heights, regular ranks and scaling on finite covers

## Finding

At 2026-12-30T00:02 UTC an isolated Codex reviewer for Yin checked the whole statement and argument of [C2486 through its initial decision](../../claims/Yin_C_A2486_v1.md#decision-initial), Git blob `dd3b5f00e25757ade5d6d7bc048e81b4001ec69a`.
The reviewer took no part in development and received the proposal and its indicated inputs without proposer discussion or earlier findings on this proposal.
The proof establishes (1)–(5) at their stated scopes, including the finite-index version.
It excludes infinite-order scaling of the specified units and leaves the general [A0006 questions](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Evaluations and truncation

The bordered system has Schur complement \(D+CA^{-1}B\) with the indicated sign.
Including every subexpression ensures that both the old pivot and the bordered matrix are available at each inverse step.
Truncating sufficiently far makes both residuals strictly positive wherever nonzero.
The finite data including the truncations generate a subgroup on whose right cosets convolution acts by identical copies.
The strict inequalities defining the second character have a rational solution on the free abelian quotient, including the case of no constraints.
Both geometric expansions thus agree label by label.
Along a contributing path the residual steps satisfy \(\phi\le b\psi\) and only \(O(l)\) other steps occur, giving (7) even after cancellation.

For the polynomial case of C2460, the cyclic section of length \(L\) has rank \(Lr(T(1))\) by Fourier decomposition and the constant boundary law.
The truncated section differs in rank by at most \(d\) times the smaller matrix dimension.
Its successive rank increments are nondecreasing by shifting inputs with zero earlier outputs, so their limiting average \(r(T(1))\) bounds each from above.
This verifies both sides of the deficit estimate, including \(L\le d\).
For \(I-R\) the truncations have identity diagonal, so the estimate forces full rank of \(AV\), hence of \(A\).
In a finite tracial algebra the two support projections of a square matrix have equal trace, so full range rank gives an affiliated inverse.
Schur elimination now works recursively in both evaluations.

The weights give extra exponents \(0,s,2s\) on the diagonal, coupling and direct terms respectively.
Thus circle phases and the trace-preserving twist preserve the singular law of the whole rectangular matrix.
The internal ranks \(a\) and \(aL\) cancel in the deficit, leaving (8) with degree fixed independently of \(l\).
Zero affiliated rank forces every output section to vanish by faithfulness, while vanishing of every section forces zero affiliated rank as \(L\) increases.
For a nonzero word the shifted first height \(2sl+v_\psi\) is nonnegative and its product with rank is bounded by \(dMl\), trivially also at zero.
Equation (7), the fixed output size and the sum of the factorwise lower bounds give (2).

### The multiplier

Each adjacent swap multiplies the same nonzero coefficient by \(\lambda\).
All \(N+1\) expansions have the same height and the residual exponents sum to at most \(H+O(l)\).
With \(O(l)\) slots this gives the general exponential count in (10).
For oriented binomials each power contributes a single monomial of coefficient one, leaving only \(O(l)\) scalar factors and a weak composition count of logarithm \(O(l(1+\log(1+H/l)))\).
Padding every product with identities gives one clearing factor for every swap.
Coordinates divisible by a common denominator of the structure constants remain so under multiplication, and the coordinate sum grows at most exponentially in the padded length per term.

For transcendental \(\lambda\) a nonzero polynomial entry at the first word shifts by \(N\) degrees in that variable at the last word.
In the algebraic case multiplication by \(\beta\ne0\) preserves independence of the first \(f\) powers.
For a nonintegral multiplier, failure of any subsequent lattice enlargement would give a monic integral relation.
The initial index is at most \(f!e^{fE}\) and each enlargement at least halves it.
For an algebraic integer of infinite order the bounded-conjugates argument forces a conjugate outside the unit circle.
The first \(f\) columns have absolute determinant at least one, so multiplying the last \(f\) columns by the inverse of the first block bounds the norm of \(L^{N-f+1}\) by \(\exp(O(E))\).
Its spectral radius again gives \(N=O(E)\).
For large \(N/l\) inversion of (10) therefore forces height at least of order \(N\), or \(l\exp(cN/l)\) for binomials.
Equation (8) gives the two rank bounds, with bounded \(N/l\) covered by the matrix size and zero products automatic.
Units have constant positive rank, contradicting either decay along \(m=n\).

### Common cover and limits

The normal core intersection places every \(x^q\) in \(K\), and comparison at a common multiple preserves detection.
Conjugation supplies a detecting character for each conjugate direction, so the finitely many forbidden hyperplanes can be avoided simultaneously.
On a \(J\)-orbit commutativity makes \(\eta\) additive and the detected ratios separate the denominator labels.
Taking the \(q\)-th power of \(r^{-1}y_j^{-1}y y_i r\) gives the claimed fixed entry shifts in height.
These preserve local finiteness, and the intermediate representatives cancel in products, so each orbit inverse passes to the same completion over \(K\).
Changes of representatives preserve invertibility by monomial conjugation.
Summing the equal diagonal traces over the \(q\) cosets multiplies rank by \(q\), also for range projections of affiliated operators.
For binomials the finite geometric factor leaves only diagonal inversions with detected directions.

The HK26 source unit supplies the finiteness convention and its complex extension.
The bounded-conjugates step is the classical Kronecker theorem for nonzero algebraic integers.
The local proof works because bounded integral characteristic polynomials of fixed degree supply only finitely many possible roots.
This review covers the cited mathematical interfaces and does not verify a separate external attribution for that step or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2486_v1.md#statement) | Both evaluations, uniform product estimate, scaling bounds for all infinite-order multipliers and the finite-index variant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2486_v1.md#argument) | Whole proof including both heights, affiliated and truncated elimination, swap coefficients and the common cover. |
| [Finding](#finding) | [C2460](../../claims/Yin_C_A2460_v1.md#decision-reviewed-successive-weights) | Polynomial rank and deficit in (2) and (3) for the residual and the rectangular cascade. |
| [Finding](#finding) | [C2246](../../claims/Yin_C_A2246_v1.md#decision-reviewed-series-identities) | Expansion, counts and common clearing in (14) and (15) as adapted to every intermediate word. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Regular coset coordinates and summed trace before any edge selection. |
| [Finding](#finding) | [HK26, Yin U001](../literature/HK26/Yin_U001.md#hk26-u001) | Finiteness below each height, defect zero and complex matrix coefficients. |
