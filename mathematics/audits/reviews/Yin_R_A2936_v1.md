---
author: Yin
---

# Conditional medians, reversed ratios and the generator test in C2946 v1

## Finding

At 2027-01-01T19:36 UTC I independently checked the full [statement](../../claims/Yin_C_A2946_v1.md#statement) and [argument](../../claims/Yin_C_A2946_v1.md#argument) of the 1 January 2027 revision for Yin.
I was an isolated review agent with no role in developing the proof.
I received the fixed claim including its attribution, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs cited below, without development discussions, assessments or prior review findings.
I find the argument valid throughout its stated scope.
The matrix conclusions impose minimality and integral ranks, and the generator conclusion concerns individual failure in a fixed group.
They leave the two determinant questions open.

### Scalar estimate and optimality

I checked [AP18, Theorem 9.1.2 and Remark 9.1.3, p. 140](../../literature/pdf/AP18.pdf#page=146) in the [undated author draft](../literature/AP18/readme.md#yin-edition).
The center is a unital von Neumann subalgebra and the regular trace is a faithful normal tracial state, so I accept its normal trace-preserving expectation and the trace Hilbert space projection formula.
I inspected the projection argument without rechecking its foundational inputs.
The rational conditional distribution functions tend to zero and one at the two ends on a common set of full measure.
Their half-mass threshold is therefore positive and finite there.
Approaching from below gives conditional mass at most half strictly below the threshold, and approaching from above gives mass at least half at or below it.
This works for atoms and uses only countably many cuts.

The full product bound in [C1312 (4)](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) and the rank comparison in [C2915](../../claims/Yin_C_A2915_v1.md#elementary-comparisons-and-the-common-cutoff) apply to rectangular affiliated products.
I checked the underlying [expansion and rank inequalities of C1192 (4)–(5)](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
Zeroing the two upper spectral parts saves exactly \(T\) times the sum of their ranks, covering the whole cost of restoring the product.
Writing \(y=h u\) with \(u\) unitary then gives the upper bound since the two costs of \(k=h/d\) and its inverse sum to \(W_T\).

For (7) the shifted interval contributes at most \(-\log t\) beyond the original integral, since the scalar spectral mass is one.
Integration with \(2t\,dt\) gives the error \(1/2\).
The adjoint exchanges \(k,s\) with \(k^{-1},s^{-1}\), and cyclicity puts both conjugations in the same direction.
The least-norm argument of [C125 v2](../../claims/Yin_C_A0125_v2.md#reduction-of-the-defect-with-one-more-group-element) applies to the pair in the Hilbert direct sum.
Finite conjugacy class sums span the invariant subspace after closure, since constant square-summable coefficients on an infinite class vanish.
The projections \(q\) and \(q_-\) each have conditional mass at least half, including any atom at \(k=1\) in both.
This gives \(2\sup_s J_T(A_s)+1\ge W_T/2\), including the infinite cutoff by commuting suprema.
The zero cutoff is immediate.
With scalar center, (7) alone gives a limiting lower ratio at least \(\tau(h\le c)\) for each fixed \(c\ge1\) when \(J(y)=\infty\).
Letting \(c\) increase and using \(J(y^{-1})<\infty\) for the upper ratio proves the asserted limit.

In the shift example the quotient and base are torsion-free.
Shifts move each nonzero base element through infinitely many positions, and conjugation by powers of a base generator changes the base part of any nonzero shift by distinct multiples of a nonzero difference.
Distinct base coordinates have product Haar law by the regular trace on their integer powers.
Thus the positive logarithm after conjugation is \(2T\) on a projection of trace \(\theta(1-\theta)\) for a nonzero shift and vanishes for a zero shift.
At half mass the indicated interior median yields ratio \(1/4\).
Below half mass the median \(1\) yields \(1-\theta\).
For each fixed \(\theta\) the denominator grows linearly with \(T\), absorbing any uniform bounded error, and then \(\theta\downarrow0\) proves upper optimality.
The examples vary \(y\) with \(T\).

### Conditional tails and shorter tests

I used the [minimal pairs of C1311](../../claims/Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure), its [rank reduction](../../claims/Yin_C_A1311_v1.md#deleting-a-row) and [C1312 under integral ranks](../../claims/Yin_C_A1312_v1.md#under-integral-ranks).
The inverse exists on the retained inputs, and every coordinate row \(e_j^*\) is a shorter test with invertible value \(e_j^*X e_i\).
On each central cut the coordinate maps are contractions, and polar decomposition preserves positive tails under adjoints.
Thus \(|X^*|=|B|^{-1}\) gives the order \(n_y\le N\) with the summed matrix trace.
The ordered difference integrates to the bounded tail distance in C1312 (1), even for infinite individual integrals.

Right continuity gives \(Q_y(u)>r\) exactly when \(n_y(r)>u\).
The rational cuts and their monotone limits give measurable versions, with finite quantiles at every positive \(u\) almost everywhere.
Integrating the ordered indicator differences on the unit interval costs at most (8).
Pairing \(u,1-u\) uses that whole interval once, so the truncation's Lipschitz bound incurs the same error.
At each level the paired difference occupies length \(\min(\overline N,1-\overline N)\), and the alternative distance adds exactly \((N-1)_+\).
The paired quantiles straddle \(\log^+ d\) almost everywhere.
For nonnegative distances the truncated sum lies between half and all of the sum of separate truncations.
The conditional mass of \(h\le d\) gives \(\tau\log^-d\le2\tau\log^-h\) by truncation, so [C1312 (2)](../../claims/Yin_C_A1312_v1.md#rows-with-fewer-terms) bounds the loss in passing to \(W_T\).
These estimates yield both constants in (3) without subtracting infinite integrals.

The common-column ratio multiplies \(y\) on the left and the adjoint common-row ratio on the right, with both reciprocals controlled.
Centrality lets the same \(d\) pass through both factors.
This proves the simultaneous bound, and cancelling any supplied common scale in \(y^{-1}s y\) gives the converse without controlling the scale itself.
For general reversed tests the middle factor \(M^{-1}R\) has bounded cost under the finite-list or uniform coefficient and nonvanishing restrictions of C1312.
For the one-term tests it is exactly \(s\), allowing unrestricted \(s\) even in the individual problem.

### State and resolvent

Along one sequence in (5), C1312 (1) gives \(J_T(X)=\Lambda+O(1)\) with \(\Lambda\to\infty\).
The product estimate propagates the small cost to each fixed word.
Using [C1311 (4)](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) on the second factor of the horizontal list leaves the coefficient of \(\Lambda\) equal to one.
The clipped list has one output row and contributes at most \(\log\sqrt{\#F}\) beyond \(T\).
The identity column supplies the matching lower bound.

In the [domination argument of C2915](../../claims/Yin_C_A2915_v1.md#positive-functionals-from-the-joint-high-spectral-projections) a column restriction has bounded integrated leakage and hence trace norm error \(O(\sqrt{\Lambda})\) before normalization.
Consequently equal limiting masses give equal functionals for nested lists.
Applying this to \(v,gv,[v,gv]\) gives invariance on bounded sequences for every fixed \(g\).
The restriction is tracial by density of group polynomials.
The [fixed quotient proof of C2915 (10)](../../claims/Yin_C_A2915_v1.md#support-over-a-fixed-quotient-and-over-varying-groups) needs only this invariance.
The quotient by the amenable radical has trivial amenable radical by closure under extensions.
For each nonidentity quotient element one can therefore choose a boundary point moved by that element to obtain the required vanishing.

The pivot \(y\) permits the one-term replacement in C1312 (6).
The finite support of \(D\) gives the numerical selection from \(n\) copies of the list in (9), and multiplication by \(D^{-1}\) after block exchange costs at most \(J(D^{-1})\).
Thus adjoining \(z\) to \(Z\) preserves the limiting mass \(n\), while \(\Lambda\le J(z)\le\Lambda+J(D^{-1})\) gives mass one for \(\varphi_z\).
Since \(Bz=e_i c\), the high left projection \(p_r(z)\) of \(z\) at \(e^r\) satisfies \(\|B p_r(z)\|\le e^{-r}\), so \(\mathrm t(p_r(z) B^*B p_r(z))\le n e^{-2r}\).
Hence \(\varphi_z(B^*B)=0\), and domination gives the lower bound one for every positive resolvent parameter.
Monotonicity gives (6) without requiring normality of the limiting state.
For trivial radical only the regular trace remains, whose resolvent limit is zero by injectivity.
The resulting positive lower limit and finiteness of the marking give the stated generator consequences.

### Source scope

I found the cited inputs adequate at these uses.
[C1190 (5)](../../claims/Yin_C_A1190_v1.md#statement) is a comparison with independent copies only.
For the boundary facts I relied on the BKKO17 statements and source inspection recorded in C2915, checking their application here.
This finding covers the new proof and the indicated upstream interfaces, without a new audit of the full upstream claims or of the external boundary theory.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2946 v1 statement](../../claims/Yin_C_A2946_v1.md#statement) | All scalar, matrix and generator assertions, including sharpness, uniformity and limits. |
| [Finding](#finding) | [C2946 v1 argument](../../claims/Yin_C_A2946_v1.md#argument) | Entire proof and the cited mathematical interfaces at the scopes specified above. |
